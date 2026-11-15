"""Exact finite-field Jacobian rank, row/column counts, and truncation audit.
Usage: rank_mod.py N planar(0/1) infl(0/1) K-list prime seed [chunk]
"""
import sys,time,json
import numpy as np
from exact_tower import Tower
from operator_jacobian import operator_jacobian,differential_orders


def rankmod(A,p,return_pivots=False):
    A=np.asarray(A,dtype=np.int64).copy()%p
    m,n=A.shape; i=0; piv=[]
    for j in range(n):
        nz=np.flatnonzero(A[i:,j])
        if not len(nz):continue
        v=i+int(nz[0]); A[[i,v]]=A[[v,i]]
        A[i,j:]=(A[i,j:]*pow(int(A[i,j]),-1,p))%p
        nz=np.flatnonzero(A[i+1:,j])+i+1
        if len(nz): A[nz,j:]=(A[nz,j:]-A[nz,j,None]*A[i,j:])%p
        piv.append(j); i+=1
        if i==m:break
    return (i,piv,A) if return_pivots else i


def run(N,planar,infl,K,p,seed,chunk=64,save=False):
    t=time.monotonic(); tw=Tower(N,K,p,planar,infl); xf=tw.random(seed)
    r,J=tw.jacobian(xf,chunk) if infl else operator_jacobian(tw,xf,orders=differential_orders(tw)); tj=time.monotonic()-t
    rank=rankmod(J,p); zero=int(np.count_nonzero(~np.any(J,axis=0)))
    out=dict(N=N,K=K,p=p,seed=seed,planar=planar,infl=infl,nx=tw.nx,rows=len(r),rank=rank,null=tw.nx-rank,zero_columns=zero,effective_null=tw.nx-rank-zero,rowdef=len(r)-rank,groups=tw.groups,jac_seconds=round(tj,3),seconds=round(time.monotonic()-t,3))
    print(json.dumps(out),flush=True)
    if save:
        np.savez_compressed(f'swarm/X1/runs/J_N{N}_K{K}_p{p}_s{seed}_pl{int(planar)}_in{int(infl)}.npz',J=J.astype(np.int64),xf=xf.astype(np.int64),r=r.astype(np.int64))
    return out

if __name__=='__main__':
    N=int(sys.argv[1]); planar=bool(int(sys.argv[2])); infl=bool(int(sys.argv[3])); Ks=list(map(int,sys.argv[4].split(',')))
    p=int(sys.argv[5]); seed=int(sys.argv[6]); chunk=int(sys.argv[7]) if len(sys.argv)>7 else 64
    for K in Ks: run(N,planar,infl,K,p,seed,chunk,save=K>=60)
