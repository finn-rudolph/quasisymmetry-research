import numpy as np
from exact_tower import Tower
from rank_mod import rankmod
for p in (65537,786433):
    for K in (14,30):
        tw=Tower(5,K,p,True);x=tw.random(1)
        idx=np.array([i for nm in ('g4','c4','P3','lam4') for i in range(tw.sl[nm].start,tw.sl[nm].stop) if tw.free[i]])
        D=np.zeros((tw.nfull,len(idx)));D[idx,np.arange(len(idx))]=1
        r,J=tw.residual(x,D);delta=np.random.default_rng(2).integers(0,p,len(idx))
        xx=x.copy();xx[idx]=(xx[idx]+delta)%p;rr,_=tw.residual(xx)
        assert np.all((rr-r-(J@delta)%p)%p==0)
        active=int(np.count_nonzero(np.any(J,axis=0)))
        print('ORDER4 EXACT AFFINITY PASS',dict(p=p,K=K,columns=len(idx),active_columns=active,rank=rankmod(J,p)),flush=True)
