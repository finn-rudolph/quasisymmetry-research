import numpy as np
from exact_tower import Tower
from cached_extension import make_cache,high_matrix,remap
for p,seed in [(65537,1),(786433,2)]:
    for N,K,pl in [(4,75,False),(4,75,True),(5,40,True)]:
        tw=Tower(N,K,p,pl);dd=np.load(f'swarm/X1/runs/J_N{N}_K{K}_p{p}_s{seed}_pl{int(pl)}_in0.npz');xf=dd['xf'].astype(float)
        ref=Tower(N,24,p,pl);xr=remap(tw,xf,ref);cache=make_cache(ref,xr)
        r,_=tw.residual(xf);idx,J=high_matrix(tw,cache,K-10);pos={int(j):i for i,j in enumerate(tw.ifree)}
        want=dd['J'][:,[pos[int(i)] for i in idx]]
        assert np.all(J==want),(N,K,p,pl,np.count_nonzero(J!=want))
        rng=np.random.default_rng(7);delta=rng.integers(0,p,len(idx));xx=xf.copy();xx[idx]=(xx[idx]+delta)%p
        rr,_=tw.residual(xx)
        assert np.all((rr-r-(J@delta)%p)%p==0)
        print('CACHE AND AFFINITY EXACT PASS',dict(N=N,K=K,p=p,planar=pl,columns=len(idx)),flush=True)
