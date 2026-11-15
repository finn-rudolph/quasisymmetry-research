import numpy as np
from exact_tower import Tower
for p in (65537,786433):
    for K in (14,30):
        tw=Tower(5,K,p,True);x=tw.random(1);D=np.zeros((tw.nfull,2))
        sig=x[tw.sl['sig']];D[tw.sl['g4'],0]=sig
        D[tw.sl['g4'].start+1:tw.sl['g4'].stop,1]=sig[:-1]
        D[tw.sl['lam4'].start,1]=-1
        _,J=tw.residual(x,D);assert np.all(J%p==0)
        idx=np.arange(tw.sl['g4'].start+K-7,tw.sl['g4'].stop)
        Z=np.zeros((tw.nfull,len(idx)));Z[idx,np.arange(len(idx))]=1
        _,J=tw.residual(x,Z);assert np.all(J%p==0)
        print('EXACT ORDER4 GAUGES/HIGH ZEROS PASS',dict(p=p,K=K,high_zero_columns=len(idx)),flush=True)
