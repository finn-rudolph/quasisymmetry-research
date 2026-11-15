"""Read-only checkpoint, status, and adaptive-step audit; no nonlinear work."""
import json,sys
from decimal import Decimal,getcontext
from exact_tower import Tower

getcontext().prec=180
path=sys.argv[1];data=json.load(open(path));records=data['records']
tau=Decimal(0);step=Decimal('0.125');accepted=None
print('attempt tau status objective_max physical_max sig1 kap0 j1 P1')
for r in records:
    if 'step_used' in r:
        cap=(1-tau)/2 if 1-tau>Decimal(r.get('endpoint_gap','1')) else step
        assert Decimal(r['step_used'])==min(step,cap)
        step=Decimal(r['step_used'])
    target=Decimal(r['tau_target'])
    assert target==min(Decimal(1),tau+step)
    seed=100+r['attempt'];K=int(path.split('homotopy_K')[1].split('_')[0])
    candidate=f'swarm/X1/runs/homotopy_N5_K{K}_s{seed}.json'
    saved=json.load(open(candidate));tw=Tower(5,K,0,True)
    assert saved['status']==r['status'] and Decimal(saved['tau'])==target
    assert Decimal(saved['rawmax'])==Decimal(r['physical_rawmax'])
    assert Decimal(saved['objective_rawmax'])==Decimal(r['objective_rawmax'])
    if target<1:assert r['status'].startswith('auxiliary_')
    units=[Decimal(saved['xf'][tw.sl[name].start+offset]) for name,offset
           in [('sig',1),('kap',0),('j1',0),('P1',0)]]
    print(r['attempt'],target,r['status'],f"{Decimal(r['objective_rawmax']):.5E}",
          f"{Decimal(r['physical_rawmax']):.5E}",*[f'{v:.6f}' for v in units])
    if r['status'] in ('auxiliary_converged','converged'):
        tau=target;accepted=candidate
        if tau<1 and r['iterations']<=8:step=min(step*Decimal('1.5'),1-tau)
    else:step/=2
assert tau==Decimal(data['tau_reached'])
if tau<1 and accepted is not None:assert accepted==data['accepted_source']
if 'next_step' in data:assert step==Decimal(data['next_step'])
print('CHECKPOINT AUDIT PASS',dict(tau=str(tau),next_step=str(step),
      accepted=accepted,physical_endpoint_reached=tau==1,records=len(records)))
