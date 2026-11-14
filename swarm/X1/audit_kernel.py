"""Distinguish unused columns, top-supported combinations and low-jet kernel."""
import sys,json,time
import numpy as np
from exact_tower import Tower
from rank_mod import rankmod

N,K,p,seed,planar,infl=map(int,sys.argv[1:7])
f=f'swarm/X1/runs/J_N{N}_K{K}_p{p}_s{seed}_pl{planar}_in{infl}.npz'
D=np.load(f); J=D['J']; tw=Tower(N,K,p,bool(planar),bool(infl))
meta=[]
for nm,sz in tw.lay:
    meta.extend((nm,j if sz==K+1 else -1) for j in range(sz))
meta=[meta[i] for i in tw.ifree]
rk=rankmod(J,p); null=J.shape[1]-rk
print('case',N,K,p,seed,planar,infl,'shape',J.shape,'rank',rk,flush=True)
zero=~np.any(J,axis=0)
print('zero columns', [meta[i] for i in np.flatnonzero(zero)],flush=True)
for cut in [0,1,2,3,4,5,8,10,15,20,30,40,50,55,60,65,70]:
    if cut>K:continue
    low=np.array([d<=cut for nm,d in meta]); high=~low
    rh=rankmod(J[:,high],p)
    proj=null-(int(high.sum())-rh)
    print(json.dumps(dict(cut=cut,low_cols=int(low.sum()),high_cols=int(high.sum()),high_rank=rh,kernel=null,projected_kernel=proj)),flush=True)
