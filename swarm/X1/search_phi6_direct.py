"""Fresh planar S5 starts, followed by continuation only after convergence.

Three unit data (sig1,kap0,P1) are free, with explicit nonzero guards. Failed
starts and iteration limits are numerical outcomes, never nonexistence claims.
"""
import os,sys,runpy,json,time
os.environ.update(X1_DIGITS='140',X1_ARB_JAC='1',X1_ARB_VALUES='1',X1_LSQ='1',
    X1_RANK_TOL='1e-25',X1_TRUST='0',X1_REUSE='2',X1_GUARD='0.05',X1_FIX='j1')
for name in ('X1_FREE_MIN','X1_INFL'):os.environ.pop(name,None)
start=time.monotonic()
for seed in (11,12,13):
    source=''
    for K in (14,18,22,24,25,26,30):
        steps=24 if K<=22 else 32
        print('DIRECT TRIAL',dict(seed=seed,K=K,source=source,elapsed=time.monotonic()-start),flush=True)
        sys.argv=['solve_decimal.py','5',str(K),'1',str(seed),str(steps)]+([source] if source else [])
        try:runpy.run_path('swarm/X1/solve_decimal.py',run_name='__main__')
        except Exception as exc:
            print('TRIAL ERROR',type(exc).__name__,str(exc),flush=True);break
        out=f'swarm/X1/runs/decimal_N5_K{K}_pl1_s{seed}.json';d=json.load(open(out))
        print('TRIAL OUTCOME',dict(seed=seed,K=K,status=d['status'],rawmax=d['rawmax']),flush=True)
        if d['status']!='converged':break
        source=out
    if source and K>=26 and d['status']=='converged':
        print('HIGH-DEGREE ZERO FOUND; stop batch for independent verification',flush=True);break
print('DIRECT BATCH DONE',time.monotonic()-start,flush=True)
