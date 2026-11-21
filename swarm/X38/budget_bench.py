# Last updated 2026-11-21 09:57 by X38 (Codex)
"""Measured closure/streaming costs at the ACTUAL X38 rectangle; no plane claims."""
import argparse
import time
import resource
import json
import numpy as np
from flint import nmod_poly,nmod_mat
import closure
import campaign

p=argparse.ArgumentParser();p.add_argument('--chunks',type=int,nargs='+',default=[2048,8192]);p.add_argument('--assembly',action='store_true')
a=p.parse_args();P=2147483647;rng=np.random.default_rng(38)
d,m,n=1591,1100,1400
A=rng.integers(1,P,size=(m+1,n+1),dtype=np.int64)
B=rng.integers(1,P,size=A.shape,dtype=np.int64)
for i in range(m+1):A[i,max(0,d-i+1):]=0;B[i,max(0,d-i+1):]=0
bound=2*m*d-m*m;q=closure.primitive(P)
for count in a.chunks:
    t=time.time();EA=closure.geom_eval(A,P,1,q,count);EB=closure.geom_eval(B,P,1,q,count);ev=time.time()-t
    pts=[pow(q,i,P) for i in range(12)];assert np.array_equal(EA[:12],closure.dense_eval(A,P,pts))
    t=time.time();vals=[int(nmod_poly(x.tolist(),P).resultant(nmod_poly(y.tolist(),P))) for x,y in zip(EA,EB)];rs=time.time()-t
    print('ACTUAL_RECTANGLE',json.dumps(dict(total=d,eliminated=m,retained=n,chunk=count,
          resultant_bound=bound,eval_pair_s=ev,scalar_resultants_s=rs,
          full_pair_hours=(ev+rs)*(bound+1)/count/3600,peak_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)),flush=True)
    del EA,EB,vals
t=time.time();G=closure.mpoly(A,P).gcd(closure.mpoly(B,P));assert G.total_degree()==0
print('BIVARIATE_GCD_DENSE seconds',time.time()-t,'terms',np.count_nonzero(A),'peak_KiB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
N=rng.integers(0,P,size=(844,1100),dtype=np.int64)
for extra in (10,34):
    acc=np.zeros((extra,844,1100),dtype=np.int64);scales=[int(x) for x in rng.integers(1,P,size=extra)]
    t=time.time()
    for _ in range(8):campaign.combine(acc,N,scales,P)
    el=time.time()-t
    print('STREAM_BUFFER extra',extra,'eight_samples_s',el,'1400_samples_minutes',el/8*1400/60,
          'bytes',acc.nbytes,'peak_KiB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
    del acc
if a.assembly:
    t=time.time();L=1433;K=1100
    V=nmod_mat([[pow(x,j,P) for j in range(L)] for x in range(101,101+L)],P)
    Y=nmod_mat(rng.integers(0,P,size=(L,K),dtype=np.int64).tolist(),P)
    setup=time.time()-t;t=time.time();C=V.solve(Y);elapsed=time.time()-t
    print('ASSEMBLY_VANDERMONDE L',L,'K',K,'setup_s',setup,'solve_s',elapsed,
          'peak_KiB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
print('BUDGET BENCH COMPLETE',flush=True)
