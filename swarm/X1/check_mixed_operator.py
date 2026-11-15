"""Exact two-prime checks of every reconstructed g4 mixed-derivative row."""
import time
import numpy as np
from exact_tower import Tower
from mixed_operator import reconstruct

start=time.monotonic()
for p in (65537,786433):
    for K in (16,30):
        tw=Tower(5,K,p,True);x=tw.random(9)
        lower=[i for nm,sz in tw.lay if nm not in ('g4','c4','P3','lam4')
               for i in range(tw.sl[nm].start,tw.sl[nm].stop) if tw.free[i]]
        D=np.zeros((tw.nfull,3));D[lower]=np.random.default_rng(37).integers(0,p,(len(lower),3))
        _,J=tw.residual(x,D);labels=list(tw.labels);probes={}
        for j in range(1,K-8+1):
            xx=x.copy();idx=tw.sl['g4'].start+j;xx[idx]=(xx[idx]+1)%p
            _,JJ=tw.residual(xx,D);direct=(JJ-J)%p
            if j<=5:probes[j]=direct
            else:
                def scalar(c):return float((c.numerator*pow(c.denominator,-1,p))%p)
                got=reconstruct(probes,labels,j,scalar,0.,lambda a:a%p)
                assert np.array_equal(got,direct),(p,K,j,np.max((got-direct)%p))
        print('MIXED OPERATOR EXACT PASS',dict(p=p,K=K,directions=3,
            rows=len(labels),g4_columns=K-8,seconds=round(time.monotonic()-start,2)),flush=True)
