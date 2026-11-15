"""Warm planar S5 continuation with derivative-based column scaling.
All stages must converge before increasing Taylor degree. This is a numerical
search, and no failed stage is interpreted as an inconsistency certificate.
"""
import os,sys,runpy,json,time
source=sys.argv[1] if len(sys.argv)>1 else 'swarm/X1/runs/decimal_N4_K30_pl1_s1.json'
seed=int(sys.argv[2]) if len(sys.argv)>2 else 41
os.environ.update(X1_DIGITS='180',X1_TARGET='1e-90',X1_ARB_JAC='1',X1_ARB_VALUES='1',
    X1_LSQ='1',X1_MIN_NORM='1',X1_RANK_TOL='1e-35',X1_TRUST='1',X1_REUSE='1',
    X1_GUARD='0.05',X1_FIX='j1',X1_COL_EQUIL='1')
for name in ('X1_FREE_MIN','X1_INFL'):os.environ.pop(name,None)
start=time.monotonic()
for K in (14,18,22,24,25,26,28,30):
    print('EQUILIBRATED STAGE',dict(K=K,seed=seed,source=source,elapsed=time.monotonic()-start),flush=True)
    sys.argv=['solve_decimal.py','5',str(K),'1',str(seed),'36',source]
    runpy.run_path('swarm/X1/solve_decimal.py',run_name='__main__')
    source=f'swarm/X1/runs/decimal_N5_K{K}_pl1_s{seed}.json'
    data=json.load(open(source))
    print('STAGE OUTCOME',dict(K=K,status=data['status'],rawmax=data['rawmax']),flush=True)
    if data['status']!='converged':break
print('EQUILIBRATED CHAIN DONE',time.monotonic()-start,flush=True)
