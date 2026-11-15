"""Independent Decimal evaluation of every GENERAL residual of a saved jet."""
import sys,json,time
from decimal import Decimal
import numpy as np
from decimal_tower import DecimalTower
for source in sys.argv[1:]:
    data=json.load(open(source));digits=max(260,data['digits']+60);t=time.monotonic()
    tw=DecimalTower(data['N'],data['K'],False,data.get('infl',False),digits=digits)
    x=np.array([Decimal(v) for v in data['xf']],dtype=object);r,_=tw.residual(x)
    print('GENERAL RECHECK',dict(source=source,N=data['N'],K=data['K'],digits=digits,
        rows=len(r),rawmax=str(max(abs(v) for v in r)),seconds=time.monotonic()-t),flush=True)
    off=0
    for tag,size,v in tw.groups:
        print(tag,'rows',size,'valid_degree',v,'rawmax',f'{max(abs(a) for a in r[off:off+size]):.8E}',flush=True);off+=size
