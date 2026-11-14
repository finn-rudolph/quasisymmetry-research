import numpy as np
from exact_tower import Tower
from rank_mod import rankmod
for p,seed in ((65537,1),(786433,2)):
    N,K=4,75;tw=Tower(N,K,p)
    data=np.load(f'swarm/X1/runs/J_N4_K75_p{p}_s{seed}_pl0_in0.npz');xf=data['xf'].astype(float);J=data['J'];base=data['r']
    meta=[]
    for nm,sz in tw.lay:meta.extend((nm,j if sz==K+1 else -1) for j in range(sz))
    high=np.array([meta[i][1]>=43 for i in tw.ifree]);rng=np.random.default_rng(31)
    rk=rankmod(J[:,high],p)
    for rep in range(3):
        dx=np.zeros(tw.nx,dtype=np.int64);dx[high]=rng.integers(0,p,size=int(high.sum()))
        xx=xf.copy();xx[tw.ifree]=(xx[tw.ifree]+dx)%p;rr,_=tw.residual(xx)
        assert np.all((rr-base-(J@dx)%p)%p==0)
    print('AFFINE VERIFIED',dict(p=p,K=K,h=43,variables=int(high.sum()),rank=rk,remaining_conditions=len(base)-rk,lower_variables=tw.nx-int(high.sum()),samples=3),flush=True)
