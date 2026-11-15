"""Test nonzero-target projection and distinguish auxiliary/physical zeros."""
import os,sys,json,runpy,time
from decimal import Decimal,getcontext
import numpy as np
from decimal_tower import DecimalTower
from arb_tower import ArbTower
from order4_projection import columns,project_order4

start=time.monotonic();getcontext().prec=180
source='swarm/X1/runs/decimal_N5_K14_pl1_s41.json';data=json.load(open(source))
tw=DecimalTower(5,14,True,digits=180);x=np.array([Decimal(v) for v in data['xf']],dtype=object)
x[tw.sl['c4'].start+1]+=100;rhs,_=tw.residual(x);assert max(abs(v) for v in rhs)>1
point='swarm/X1/runs/homotopy_test_point.json'
with open(point,'w') as f:json.dump(dict(N=5,K=14,planar=True,infl=False,digits=180,status='auxiliary_test_point',xf=[str(v) for v in x]),f,indent=2)
a=ArbTower(5,14,True,digits=190);trial=x.copy();trial[columns(a)]+=Decimal(10000)
weights=np.array([1/max(Decimal(1),abs(v)) for v in rhs],dtype=object)
objective=project_order4(a,trial,weights,160,target=rhs)
direct=DecimalTower(5,14,True,digits=240);physical,_=direct.residual(trial)
assert max(abs(v) for v in physical-rhs)<Decimal('1e-100')
assert max(abs(v) for v in physical)>1 and max(abs(v) for v in objective)<Decimal('1e-100')
print('NONZERO RHS AFFINE PROJECTION PASS',flush=True)
os.environ.update(X1_DIGITS='140',X1_TARGET='1e-60',X1_ARB_JAC='1',X1_ARB_VALUES='1',
    X1_LSQ='1',X1_MIN_NORM='1',X1_REUSE='1',X1_ORDER4_GAUGE='1',X1_FIX='',
    X1_ORDER4_PROJECT='1',X1_ORDER4_REDUCED='1')
for key in ('X1_INFL','X1_FREE_MIN','X1_STOP_FILE'):os.environ.pop(key,None)
for seed,src,rr,aux in ((999,point,rhs,True),(998,source,rhs*0,False)):
    rhsfile=f'swarm/X1/runs/homotopy_test_rhs_{seed}.json'
    with open(rhsfile,'w') as f:json.dump(dict(N=5,K=14,tau='0.5' if aux else '1',rhs=[str(v) for v in rr]),f,indent=2)
    os.environ['X1_RHS_FILE']=rhsfile
    sys.argv=['solve_homotopy.py','5','14','1',str(seed),'0',src]
    runpy.run_path('swarm/X1/solve_homotopy.py',run_name='__main__')
    saved=json.load(open(f'swarm/X1/runs/homotopy_N5_K14_s{seed}.json'))
    assert saved['status']==('auxiliary_converged' if aux else 'converged')
    assert Decimal(saved['objective_rawmax'])<Decimal('1e-60')
    assert (Decimal(saved['rawmax'])>1) if aux else (Decimal(saved['rawmax'])<Decimal('1e-60'))
    print('RHS STATUS/RESIDUAL PASS',dict(auxiliary=aux,status=saved['status'],physical_rawmax=saved['rawmax']),flush=True)
print('HOMOTOPY BOOKKEEPING PASS seconds',time.monotonic()-start,flush=True)
