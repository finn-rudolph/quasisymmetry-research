"""Does an affine tail supply all four new equations modulo the old rows?"""
import numpy as np,time
from exact_tower import Tower
from rank_mod import rankmod
for p in (65537,786433):
    for K in (27,35,43,60,75):
        t=time.monotonic();tw=Tower(4,K,p,True,True);x=tw.random(1)
        h=max(K-14,15,(K+14)//2+1)
        idx=np.array([tw.sl[nm].start+k for nm,sz in tw.lay
            if sz==K+1 and np.any(tw.free[tw.sl[nm]]) for k in range(h,K+1)])
        D=np.zeros((tw.nfull,len(idx)));D[idx,np.arange(len(idx))]=1
        r,J=tw.residual(x,D)
        tops={tag:v for tag,size,v in tw.groups}
        old=[i for i,(tag,harm,k) in enumerate(tw.labels) if tag.startswith('pt_') or k<tops[tag]]
        rn=rankmod(J,p);ro=rankmod(J[old],p)
        print(dict(p=p,K=K,h=h,columns=len(idx),rank=rn,old_rank=ro,
            extension_rank=rn-ro,seconds=time.monotonic()-t),flush=True)
