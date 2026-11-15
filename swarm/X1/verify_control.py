"""Independent precision/mode checks of a saved decimal Phi5 control."""
import sys,json,time
from decimal import Decimal
import numpy as np
from decimal_tower import DecimalTower
from cached_extension import remap
source=sys.argv[1];digits=int(sys.argv[2]) if len(sys.argv)>2 else 360
d=json.load(open(source));N,K=d['N'],d['K'];x=np.array([Decimal(v) for v in d['xf']],dtype=object)
# Full general residual (includes the cosine equations omitted by planar symmetry).
t=time.monotonic();tw=DecimalTower(N,K,False,digits=digits);r,_=tw.residual(x)
print('GENERAL RECHECK',dict(N=N,K=K,digits=digits,rows=len(r),rawmax=str(max(abs(v) for v in r)),seconds=round(time.monotonic()-t,2)),flush=True)
off=0
for tag,size,v in tw.groups:
    print(tag,'rows',size,'degree',v,'rawmax',max(abs(a) for a in r[off:off+size]),flush=True);off+=size
print('NORMALISATIONS', {nm:str(x[i]) for nm,i in [('sig0',tw.sl['sig'].start),('sig1',tw.sl['sig'].start+1),('kap0',tw.sl['kap'].start),('j1',tw.sl['j1'].start),('P1',tw.sl['P1'].start)]},flush=True)
for nm in ('sig','kap','g2','g4'):
    sl=tw.sl[nm];ks=[k for k in (10,20,30,40,50,60,65) if k<=K-10]
    growth={k:float(abs(x[sl.start+k])**(Decimal(1)/k)) for k in ks if x[sl.start+k]}
    print('COEFFICIENT ROOTS',nm,growth,flush=True)
