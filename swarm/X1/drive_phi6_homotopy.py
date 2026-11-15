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
start=time.monotonic();records=[];status='partial_auxiliary_path'
os.environ.update(X1_DIGITS='140',X1_TARGET='1e-50',X1_ARB_JAC='1',X1_ARB_VALUES='1',
    X1_LSQ='1',X1_MIN_NORM='1',X1_RANK_TOL='1e-35',X1_TRUST='1',X1_REUSE='1',
    X1_GUARD='0.05',X1_FIX='',X1_COL_EQUIL='1',X1_ORDER4_GAUGE='1',
    X1_ORDER4_PROJECT='1',X1_ORDER4_REDUCED='1')
for key in ('X1_FREE_MIN','X1_INFL'):os.environ.pop(key,None)
for attempt in range(12):
    stop=os.environ.get('X1_STOP_FILE','')
    if stop and os.path.exists(stop):status='stopped_at_checkpoint';break
    target_tau=min(Decimal(1),tau+step);seed=100+attempt
    rhs_file=f'swarm/X1/runs/homotopy_rhs_K{K}_{seed}.json'
    with open(rhs_file,'w') as f:json.dump(dict(N=5,K=K,tau=str(target_tau),base_source=source,rhs=[str((1-target_tau)*v) for v in base]),f,indent=2)
    os.environ['X1_RHS_FILE']=rhs_file
    print('HOMOTOPY ATTEMPT',dict(attempt=attempt,tau_from=str(tau),tau_target=str(target_tau),step=str(step),source=accepted),flush=True)
    sys.argv=['solve_homotopy.py','5',str(K),'1',str(seed),'14',accepted]
    state=runpy.run_path('swarm/X1/solve_homotopy.py',run_name='__main__')
    candidate=f'swarm/X1/runs/homotopy_N5_K{K}_s{seed}.json';result=json.load(open(candidate))
    success=result['status'] in ('auxiliary_converged','converged')
    record=dict(attempt=attempt,tau_target=str(target_tau),status=result['status'],objective_rawmax=result['objective_rawmax'],physical_rawmax=result['rawmax'],iterations=state['it'])
    records.append(record);print('HOMOTOPY OUTCOME',record,flush=True)
    if success:
        tau=target_tau;accepted=candidate
        if tau==1:
            status='physical_zero_needs_refinement';break
        if state['it']<=8:step=min(step*Decimal('1.5'),1-tau)
    else:
        step/=2
        if step<Decimal(1)/64:break
    with open(f'swarm/X1/runs/homotopy_K{K}_summary.json','w') as f:json.dump(dict(status=status,tau_reached=str(tau),accepted_source=accepted,records=records),f,indent=2)
if tau==1:
    os.environ.pop('X1_RHS_FILE',None)
    os.environ.update(X1_DIGITS='220',X1_TARGET='1e-120',X1_REUSE='1')
    sys.argv=['solve_decimal.py','5',str(K),'1','120','24',accepted]
    runpy.run_path('swarm/X1/solve_decimal.py',run_name='__main__')
    refined=f'swarm/X1/runs/decimal_N5_K{K}_pl1_s120.json';rr=json.load(open(refined))
    if rr['status']=='converged':accepted=refined;status='physical_zero_refined'
with open(f'swarm/X1/runs/homotopy_K{K}_summary.json','w') as f:json.dump(dict(status=status,tau_reached=str(tau),accepted_source=accepted,records=records,seconds=time.monotonic()-start),f,indent=2)
print('HOMOTOPY DONE',dict(status=status,tau_reached=str(tau),accepted_source=accepted,seconds=time.monotonic()-start),flush=True)
