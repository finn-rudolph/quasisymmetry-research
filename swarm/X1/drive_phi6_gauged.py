"""S5 search with proved local order4 gauges and every physical unit free.

Stage order is explicit; only a separately Decimal-verified numerical zero
is passed to a higher degree. Failures are search outcomes, not obstructions.
"""
import os,sys,runpy,json,time
source=sys.argv[1]
degrees=[int(k) for k in sys.argv[2].split(',')]
seed=int(sys.argv[3]) if len(sys.argv)>3 else 42
steps=int(sys.argv[4]) if len(sys.argv)>4 else 28
os.environ.update(X1_DIGITS='200',X1_TARGET='1e-100',X1_ARB_JAC='1',X1_ARB_VALUES='1',
    X1_LSQ='1',X1_MIN_NORM='1',X1_RANK_TOL='1e-40',X1_TRUST='1',X1_REUSE='1',
    X1_GUARD='0.05',X1_FIX=os.environ.get('X1_GAUGED_FIX',''),X1_COL_EQUIL='1',X1_ORDER4_GAUGE='1')
for name in ('X1_FREE_MIN','X1_INFL'):os.environ.pop(name,None)
start=time.monotonic()
for K in degrees:
    print('GAUGED STAGE',dict(K=K,seed=seed,source=source,elapsed=time.monotonic()-start),flush=True)
    sys.argv=['solve_decimal.py','5',str(K),'1',str(seed),str(steps),source]
    runpy.run_path('swarm/X1/solve_decimal.py',run_name='__main__')
    source=f'swarm/X1/runs/decimal_N5_K{K}_pl1_s{seed}.json'
    data=json.load(open(source))
    print('STAGE OUTCOME',dict(K=K,status=data['status'],rawmax=data['rawmax']),flush=True)
    if data['status']!='converged':break
print('GAUGED CHAIN DONE',time.monotonic()-start,flush=True)
