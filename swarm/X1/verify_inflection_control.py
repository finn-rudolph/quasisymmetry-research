import sys,json,time
from decimal import Decimal
import numpy as np
from decimal_tower import DecimalTower
d=json.load(open(sys.argv[1]));assert d.get('infl')
digits=int(sys.argv[2]) if len(sys.argv)>2 else d['digits']+50
t=time.monotonic();tw=DecimalTower(d['N'],d['K'],False,True,digits=digits)
x=np.array([Decimal(v) for v in d['xf']],dtype=object);r,_=tw.residual(x)
print('GENERAL INFLECTION RECHECK',dict(N=d['N'],K=d['K'],digits=digits,rows=len(r),rawmax=str(max(abs(v) for v in r)),seconds=time.monotonic()-t),flush=True)
off=0
for tag,size,v in tw.groups:
    print(tag,size,v,'rawmax',max(abs(a) for a in r[off:off+size]),flush=True);off+=size
print('UNITS',dict(sig0=str(x[tw.sl['sig'].start]),sig1=str(x[tw.sl['sig'].start+1]),sig2=str(x[tw.sl['sig'].start+2]),nu0=str(x[tw.sl['kap'].start]),j1=str(x[tw.sl['j1'].start]),P1=str(x[tw.sl['P1'].start])),flush=True)
