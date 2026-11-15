"""Read-only checkpoint, status, and adaptive-step audit; no nonlinear work."""
import json,sys
from decimal import Decimal,getcontext
from exact_tower import Tower

getcontext().prec=180
path=sys.argv[1];data=json.load(open(path));records=data['records']
K=int(path.split('homotopy_K')[1].split('_')[0]);tw=Tower(5,K,0,True)
base_source=data.get('base_source')
if base_source is None:
    base_source=json.load(open(f"swarm/X1/runs/homotopy_rhs_K{K}_{100+records[0]['attempt']}.json"))['base_source']
base_data=json.load(open(base_source));old=Tower(5,base_data['K'],0,True)
base=[Decimal(0)]*tw.nfull
for name,new_slice in tw.sl.items():
    if name not in old.sl:continue
    old_slice=old.sl[name]
    for j in range(min(new_slice.stop-new_slice.start,old_slice.stop-old_slice.start)):
        base[new_slice.start+j]=Decimal(base_data['xf'][old_slice.start+j])
tau=Decimal(data.get('initial_tau','0'));step=Decimal(data.get('initial_step','.125'));accepted=data.get('initial_source')
if tau:
    initial=json.load(open(accepted))
    assert initial['status']=='auxiliary_converged' and Decimal(initial['tau'])==tau
    assert Decimal(initial['objective_rawmax'])<Decimal('1e-50')
    print('REFINED INITIAL POINT',accepted,'tau',tau,'parent_summary',data.get('parent_summary'))
print('attempt tau status objective_max physical_max sig1 kap0 j1 P1 max_abs_coefficient max_change_from_padded_seed')
for r in records:
    if 'step_used' in r:
        cap=(1-tau)/2 if 1-tau>Decimal(r.get('endpoint_gap','1')) else step
        assert Decimal(r['step_used'])==min(step,cap)
        step=Decimal(r['step_used'])
    target=Decimal(r['tau_target'])
    assert target==min(Decimal(1),tau+step)
    seed=100+r['attempt']
    candidate=f'swarm/X1/runs/homotopy_N5_K{K}_s{seed}.json'
    saved=json.load(open(candidate))
    assert saved['status']==r['status'] and Decimal(saved['tau'])==target
    assert Decimal(saved['rawmax'])==Decimal(r['physical_rawmax'])
    assert Decimal(saved['objective_rawmax'])==Decimal(r['objective_rawmax'])
    if target<1:assert r['status'].startswith('auxiliary_')
    units=[Decimal(saved['xf'][tw.sl[name].start+offset]) for name,offset
           in [('sig',1),('kap',0),('j1',0),('P1',0)]]
    print(r['attempt'],target,r['status'],f"{Decimal(r['objective_rawmax']):.5E}",
          f"{Decimal(r['physical_rawmax']):.5E}",*[f'{v:.6f}' for v in units],
          f"{max(Decimal(v).copy_abs() for v in saved['xf']):.5E}",
          f"{max((Decimal(v)-b).copy_abs() for v,b in zip(saved['xf'],base)):.5E}")
    if r['status'] in ('auxiliary_converged','converged'):
        tau=target;accepted=candidate
        if tau<1 and r['iterations']<=8:step=min(step*Decimal('1.5'),1-tau)
    else:step/=2
assert tau==Decimal(data['tau_reached'])
if tau<1 and accepted is not None:assert accepted==data['accepted_source']
if 'next_step' in data:assert step==Decimal(data['next_step'])
print('CHECKPOINT AUDIT PASS',dict(tau=str(tau),next_step=str(step),
      accepted=accepted,physical_endpoint_reached=tau==1,records=len(records)))
