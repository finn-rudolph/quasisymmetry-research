import sys,json
import numpy as np
from exact_tower import Tower
from rank_mod import rankmod
N,K,p,seed,planar,infl=map(int,sys.argv[1:7]); tw=Tower(N,K,p,bool(planar),bool(infl))
f=f'swarm/X1/runs/J_N{N}_K{K}_p{p}_s{seed}_pl{planar}_in{infl}.npz';data=np.load(f);J=data['J']
rk,piv,R=rankmod(J,p,True); n=J.shape[1]; free=sorted(set(range(n))-set(piv)); V=np.zeros((n,len(free)),dtype=np.int64);V[free,np.arange(len(free))]=1
for i,j in reversed(list(enumerate(piv))):V[j]=(-R[i,j+1:]@V[j+1:])%p
assert np.all((J@V)%p==0)
meta=[]
for nm,sz in tw.lay:meta.extend((nm,j if sz==K+1 else -1) for j in range(sz))
meta=[meta[i] for i in tw.ifree]
for nm,sz in tw.lay:
    rows=[i for i,(name,d) in enumerate(meta) if name==nm and d<=10]
    if rows:
        rr=rankmod(V[rows],p)
        print(nm,'rank projection low<=10',rr,'nonzero degrees',[meta[rows[k]][1] for k in range(len(rows)) if np.any(V[rows[k]])],flush=True)
for names in [('sig','kap','tau'),('sig','kap','tau','q','j1'),('f2','g2','c2','P1','lam2'),('f3','c3','j3'),('f4','g4','c4','P3','lam4')]:
    rows=[i for i,(nm,d) in enumerate(meta) if nm in names and d<=10]
    print('GROUP',names,'projection dim',rankmod(V[rows],p),flush=True)
