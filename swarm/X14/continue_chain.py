"""One-degree continuation, independent GENERAL check before every next stage.
No stage failure is called an obstruction. Checkpoint index survives timeouts.
"""
import os,sys,runpy,json,time,contextlib
sys.path.insert(0,'swarm/X1')
import numpy as np
from decimal import Decimal
from decimal_tower import DecimalTower
source=sys.argv[1];degrees=[int(v) for v in sys.argv[2].split(',')];steps=int(sys.argv[3]) if len(sys.argv)>3 else 32
os.environ.update(X14_ALL_GAUGES='1',X1_DIGITS='180',X1_TARGET='1e-90',X1_ARB_JAC='1',X1_ARB_VALUES='1',
 X1_LSQ='1',X1_COL_EQUIL='1',X1_FIX='',X1_GUARD='.05',X1_REUSE='1',X1_STOP_FILE='swarm/X14/runs/STOP_chain')
records=[];started=time.monotonic()
tag=os.environ.get('X14_CHAIN_TAG','chain');base=int(os.environ.get('X14_SEED_BASE','1000'))
assert tag.replace('_','').isalnum()
index=f'swarm/X14/runs/{tag}_index.json'
for K in degrees:
 seed=base+K;out=f'swarm/X14/runs/decimal_N5_K{K}_pl1_s{seed}.json';log=f'swarm/X14/runs/{tag}_K{K}.txt'
 print('STAGE START',K,'source',source,'log',log,flush=True)
 record=dict(K=K,source=source,output=out,log=log,status='running');records.append(record)
 json.dump(records,open(index,'w'),indent=2)
 sys.argv=['swarm/X14/solve_decimal.py','5',str(K),'1',str(seed),str(steps),source]
 with open(log,'w',buffering=1) as stream,contextlib.redirect_stdout(stream),contextlib.redirect_stderr(stream):
  runpy.run_path('swarm/X14/solve_decimal.py',run_name='__main__')
 data=json.load(open(out));record.update(status=data['status'],rawmax=data['rawmax'])
 if data['status']=='converged':
  tw=DecimalTower(5,K,False,digits=300);x=np.array([Decimal(v) for v in data['xf']],dtype=object);r,_=tw.residual(x)
  raw=max(abs(v) for v in r);record.update(general_rows=len(r),general_rawmax=str(raw))
  if raw>=Decimal('1e-75'):record['status']='general_check_failed'
 json.dump(records,open(index,'w'),indent=2)
 print('STAGE END',json.dumps(record),'elapsed',round(time.monotonic()-started,2),flush=True)
 if record['status']!='converged':break
 source=out
print('CHAIN ENDED',round(time.monotonic()-started,2),flush=True)
