"""Nonlinear finite-field Newton experiment. A non-convergent run is NOT an obstruction.
Uses largest derivative orders as pivots and holds the non-pivots fixed.
"""
import sys,time,json
import numpy as np
from exact_tower import Tower
from rank_mod import rankmod


def solve(A,b,p):
    n=A.shape[1]; rk,piv,R=rankmod(np.column_stack([A,b]),p,True)
    if n in piv: return None,rk-1
    x=np.zeros(n,dtype=np.int64)
    for i,j in reversed(list(enumerate(piv))):
        # One dot product fits int64 with the primes used here.
        x[j]=(R[i,n]-R[i,j+1:n]@x[j+1:])%p
    return x,rk


def main(N,K,planar,p,seed,steps):
    tw=Tower(N,K,p,planar); rng=np.random.default_rng(seed)
    xf=np.zeros(tw.nfull)
    meta=[]
    for nm,sz in tw.lay:
        meta.extend((nm,j if sz==K+1 else -1) for j in range(sz))
        sl=tw.sl[nm]
        if sz==K+1: xf[sl.start:sl.start+min(3,sz)]=rng.integers(1,9,size=min(3,sz))
        else: xf[sl]=rng.integers(1,9,size=sz)
    xf[~tw.free]=0; xf[tw.sl['sig'].start]=1
    metas=[meta[i] for i in tw.ifree]
    priority=sorted(range(tw.nx),key=lambda i:metas[i][1],reverse=True)
    pivots=None; start=time.monotonic()
    for it in range(steps+1):
        rr,J=tw.jacobian(xf); rr=rr.astype(np.int64)
        nz=np.flatnonzero(rr); prefix=min((tw.labels[i][2] for i in nz),default=999)
        print(json.dumps(dict(N=N,K=K,planar=planar,p=p,seed=seed,it=it,nonzero=len(nz),first_degree=prefix,seconds=round(time.monotonic()-start,2))),flush=True)
        if not len(nz):
            out=f'swarm/X1/runs/solution_N{N}_K{K}_pl{int(planar)}_p{p}_s{seed}.npz'
            np.savez_compressed(out,xf=xf.astype(np.int64),pivots=np.array(pivots),p=p,N=N,K=K,planar=planar)
            print('EXACT SOLUTION',out,'rank',rankmod(J,p),flush=True); return True
        if it==steps:break
        if pivots is None:
            rk,cols,_=rankmod(J[:,priority],p,True)
            pivots=[priority[i] for i in cols]
            print('fixed pivot rank',rk,'rows',len(rr),'lowest pivot degrees',sorted([metas[i] for i in pivots],key=lambda a:a[1])[:14],flush=True)
        dx,rank=solve(J[:,pivots],-rr,p)
        if dx is None:
            print('linear Newton step inconsistent; NOT nonlinear nonexistence',rank,len(rr),flush=True);return False
        xf[tw.ifree[pivots]]=(xf[tw.ifree[pivots]]+dx)%p
    print('NO CONVERGENCE (not a proof)',flush=True)
    return False

if __name__=='__main__':
    N,K,planar,p,seed,steps=map(int,sys.argv[1:7]); main(N,K,bool(planar),p,seed,steps)
