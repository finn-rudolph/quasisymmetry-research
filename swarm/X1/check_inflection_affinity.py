import numpy as np
from exact_tower import Tower
for p,seed in [(65537,1),(786433,2)]:
    for K,planar in [(19,True),(27,True),(43,True),(75,False)]:
        tw=Tower(4,K,p,planar,True);x=tw.random(seed);h=max(K-14,15,(K+14)//2+1)
        idx=np.array([tw.sl[nm].start+k for nm,sz in tw.lay if sz==K+1 and np.any(tw.free[tw.sl[nm]]) for k in range(h,K+1)])
        D=np.zeros((tw.nfull,len(idx)));D[idx,np.arange(len(idx))]=1
        r,J=tw.residual(x,D);rng=np.random.default_rng(27);delta=rng.integers(0,p,len(idx))
        xx=x.copy();xx[idx]=(xx[idx]+delta)%p;rr,_=tw.residual(xx)
        assert np.all((rr-r-(J@delta)%p)%p==0)
        pts=[i for i,v in enumerate(tw.labels) if v[0].startswith('pt_')]
        assert np.all(J[pts]==0) and np.all(rr[pts]==r[pts])
        print('EXACT INFLECTION AFFINITY PASS',dict(p=p,K=K,planar=planar,h=h,columns=len(idx)),flush=True)
