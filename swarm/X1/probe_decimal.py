import sys,time
import numpy as np
from decimal_tower import DecimalTower
from exact_tower import Tower
N,K,planar=map(int,sys.argv[1:4]); t=time.monotonic(); tw=DecimalTower(N,K,bool(planar)); tr=Tower(N,K,0,bool(planar))
xf=np.zeros(tw.nfull);xf[tw.sl['sig'].start]=1;xf[tw.sl['sig'].start+1]=1;xf[tw.sl['kap'].start]=1;xf[tw.sl['j1'].start]=1;xf[tw.sl['P1'].start]=1
r,_=tw.residual(xf); rr,_=tr.residual(xf)
print('DECIMAL value seconds',time.monotonic()-t,'relative vs real',np.max(np.abs(np.array(r,float)-rr))/(1+np.max(np.abs(rr))),flush=True)
D=np.zeros((tw.nfull,1));D[tw.sl['sig'].start+2]=1
t=time.monotonic();r,j=tw.residual(xf,D);print('DECIMAL one tangent seconds',time.monotonic()-t,'max',max(abs(x) for x in j[:,0]),flush=True)
