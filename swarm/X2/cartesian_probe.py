"""Projected pure-gauge kernel in Cartesian coordinates at arbitrary B jets.

Extra allowed level ensures the anomalous highest Raychaudhuri row vanishes.
"""
import sys
import time
import numpy as np
sys.path.insert(0,'swarm/M12')
sys.path.insert(0,'swarm/P1')
from m12lib import P, S3, rank
from vext import build, solovev_B, random_B

N=int(sys.argv[1]);mode=sys.argv[2];L=N+2;m=N-2
start=time.time()
if mode=='seed':
    B,_,_=solovev_B(L+2)
else:
    B=random_B(L+2,np.random.default_rng(9))
    if mode=='divfree':
        # Retain Bx,By, choose the z-dependent coefficients of Bz so div B=0.
        divxy=B[0].d(0)+B[1].d(1)
        B[2].a[:,:,1:]=0
        for k in range(B[2].n):
            B[2].a[:,:,k+1]=-divxy.a[:,:,k]*pow(k+1,P-2,P)%P
        B[2].a[~S3.mask(B[2].n)]=0
        div=(B[0].d(0)+B[1].d(1)+B[2].d(2)).a
        assert not div[np.indices(div.shape).sum(axis=0)<B[2].n].any()
M,meta,rows=build(B,L)
degrees=np.array([sum(mo) for c,mo in meta])
for low in (m+1,m+2,m+3):
    cols=degrees>=low;higher=degrees>low
    r=rank(M[:,cols]);rh=rank(M[:,higher])
    print({'prime':P,'N':N,'mode':mode,'leading_zeta_degree':low,
           'projected_dim':int((degrees==low).sum())-r+rh,
           'nullity':int(cols.sum())-r,'seconds':round(time.time()-start,1)},flush=True)
