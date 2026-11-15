"""Turn on one new Taylor degree with an explicitly labelled auxiliary RHS.

For tau<1, solves F(x)=(1-tau)F(seed), NOT the original physical equations.
Only tau=1 followed by independent Decimal refinement is a new S5 zero.
"""
import os,sys,json,time,runpy
from decimal import Decimal,getcontext
import numpy as np
from decimal_tower import DecimalTower
from exact_tower import Tower
from cached_extension import remap

source=sys.argv[1];K=int(sys.argv[2]);getcontext().prec=180
data=json.load(open(source));assert data['N']==5 and data['K']==K-1
old=Tower(5,K-1,0,True);tw=DecimalTower(5,K,True,digits=180)
x=remap(old,np.array([Decimal(v) for v in data['xf']],dtype=object),tw)
base,_=tw.residual(x);tau=Decimal(0);step=Decimal('0.125');accepted=source
start=time.monotonic();records=[];status='partial_auxiliary_path';first_attempt=0
resume=os.environ.get('X1_HOMOTOPY_RESUME','')
start_state=os.environ.get('X1_HOMOTOPY_START_STATE','');assert not (resume and start_state)
initial_tau=Decimal(0);initial_step=Decimal('0.125');initial_source=source;parent_summary=None
if start_state:
    state=json.load(open(start_state));assert state['base_source']==source
    tau=initial_tau=Decimal(state['initial_tau']);step=initial_step=Decimal(state['initial_step'])
    accepted=initial_source=state['initial_source'];first_attempt=state['first_attempt']
    parent_summary=state['parent_summary'];point=json.load(open(accepted))
    assert point['status']=='auxiliary_converged' and Decimal(point['tau'])==tau
    assert Decimal(point['objective_rawmax'])<Decimal('1e-50') and 0<tau<1
    print('HOMOTOPY REFINED START',state,flush=True)
if resume:
    prior=json.load(open(resume));records=prior['records']
    initial_tau=Decimal(prior.get('initial_tau','0'));initial_step=Decimal(prior.get('initial_step','.125'))
    initial_source=prior.get('initial_source',source);parent_summary=prior.get('parent_summary')
    tau=initial_tau;step=initial_step
    # Reconstruct the adaptive step from recorded outcomes, including older
    # summaries written before next_step was explicitly recorded.
    for record in records:
        if 'step_used' in record:step=Decimal(record['step_used'])
        if record['status'] in ('auxiliary_converged','converged'):
            tau=Decimal(record['tau_target'])
            if record['iterations']<=8:step=min(step*Decimal('1.5'),1-tau)
        else:step/=2
    assert tau==Decimal(prior['tau_reached']) and tau<1
    accepted=prior['accepted_source'];first_attempt=max(r['attempt'] for r in records)+1
    print('HOMOTOPY RESUME',dict(tau=str(tau),step=str(step),source=accepted,first_attempt=first_attempt),flush=True)
attempts=int(os.environ.get('X1_HOMOTOPY_ATTEMPTS','12'))
corrector_steps=int(os.environ.get('X1_HOMOTOPY_CORRECTOR_STEPS','14'))
minimum_step=Decimal(os.environ.get('X1_HOMOTOPY_MIN_STEP',str(Decimal(1)/64)))
endpoint_gap=Decimal(os.environ.get('X1_HOMOTOPY_ENDPOINT_GAP','1'))
assert attempts>0 and corrector_steps>0 and minimum_step>0 and 0<endpoint_gap<=1
lineage=dict(initial_tau=str(initial_tau),initial_step=str(initial_step),initial_source=initial_source,parent_summary=parent_summary)
stop_reason='attempt_limit'
os.environ.update(X1_DIGITS='140',X1_TARGET='1e-50',X1_ARB_JAC='1',X1_ARB_VALUES='1',
    X1_LSQ='1',X1_MIN_NORM='1',X1_RANK_TOL='1e-35',X1_TRUST='1',X1_REUSE='1',
    X1_GUARD='0.05',X1_FIX='',X1_COL_EQUIL='1',X1_ORDER4_GAUGE='1',
    X1_ORDER4_PROJECT='1',X1_ORDER4_REDUCED='1')
for key in ('X1_FREE_MIN','X1_INFL'):os.environ.pop(key,None)
for attempt in range(first_attempt,first_attempt+attempts):
    stop=os.environ.get('X1_STOP_FILE','')
    if stop and os.path.exists(stop):status='stopped_at_checkpoint';stop_reason='stop_file';break
    if step<minimum_step:stop_reason='minimum_step';break
    # Optional cautious approach: halve the remaining gap before repeatedly
    # attempting a large final jump. The default preserves the original run.
    if 1-tau>endpoint_gap:step=min(step,(1-tau)/2)
    target_tau=min(Decimal(1),tau+step);seed=100+attempt
    rhs_file=f'swarm/X1/runs/homotopy_rhs_K{K}_{seed}.json'
    with open(rhs_file,'w') as f:json.dump(dict(N=5,K=K,tau=str(target_tau),base_source=source,rhs=[str((1-target_tau)*v) for v in base]),f,indent=2)
    os.environ['X1_RHS_FILE']=rhs_file
    print('HOMOTOPY ATTEMPT',dict(attempt=attempt,tau_from=str(tau),tau_target=str(target_tau),step=str(step),source=accepted),flush=True)
    sys.argv=['solve_homotopy.py','5',str(K),'1',str(seed),str(corrector_steps),accepted]
    state=runpy.run_path('swarm/X1/solve_homotopy.py',run_name='__main__')
    candidate=f'swarm/X1/runs/homotopy_N5_K{K}_s{seed}.json';result=json.load(open(candidate))
    success=result['status'] in ('auxiliary_converged','converged')
    record=dict(attempt=attempt,tau_target=str(target_tau),step_used=str(step),endpoint_gap=str(endpoint_gap),status=result['status'],objective_rawmax=result['objective_rawmax'],physical_rawmax=result['rawmax'],iterations=state['it'])
    records.append(record);print('HOMOTOPY OUTCOME',record,flush=True)
    if success:
        tau=target_tau;accepted=candidate
        if tau==1:
            status='physical_zero_needs_refinement';stop_reason='physical_endpoint';break
        if state['it']<=8:step=min(step*Decimal('1.5'),1-tau)
    else:
        step/=2
        if step<minimum_step:stop_reason='minimum_step';break
    with open(f'swarm/X1/runs/homotopy_K{K}_summary.json','w') as f:json.dump(dict(status=status,tau_reached=str(tau),next_step=str(step),base_source=source,accepted_source=accepted,records=records,**lineage),f,indent=2)
if tau==1:
    os.environ.pop('X1_RHS_FILE',None)
    os.environ.update(X1_DIGITS='220',X1_TARGET='1e-120',X1_REUSE='1')
    sys.argv=['solve_decimal.py','5',str(K),'1','120','24',accepted]
    runpy.run_path('swarm/X1/solve_decimal.py',run_name='__main__')
    refined=f'swarm/X1/runs/decimal_N5_K{K}_pl1_s120.json';rr=json.load(open(refined))
    if rr['status']=='converged':accepted=refined;status='physical_zero_refined'
with open(f'swarm/X1/runs/homotopy_K{K}_summary.json','w') as f:json.dump(dict(status=status,tau_reached=str(tau),next_step=str(step),minimum_step=str(minimum_step),stop_reason=stop_reason,base_source=source,accepted_source=accepted,records=records,seconds=time.monotonic()-start,**lineage),f,indent=2)
print('HOMOTOPY DONE',dict(status=status,tau_reached=str(tau),accepted_source=accepted,stop_reason=stop_reason,seconds=time.monotonic()-start),flush=True)
