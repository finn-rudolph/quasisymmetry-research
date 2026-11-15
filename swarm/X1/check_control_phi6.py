"""Evaluate the next radial obstruction on the numerical planar Phi5 control.
Tests c4 variation separately; c5,j5 independence has a written proof.
"""
import sys,json,time
from decimal import Decimal
import numpy as np
from decimal_tower import DecimalTower
from cached_extension import remap
source=sys.argv[1];d=json.load(open(source));digits=int(sys.argv[2]) if len(sys.argv)>2 else 150
old=DecimalTower(d['N'],d['K'],True,digits=digits);x=np.array([Decimal(v) for v in d['xf']],dtype=object)
tw=DecimalTower(5,24,True,digits=digits);xf=remap(old,x,tw)
r,_=tw.residual(xf);inds=[i for i,lab in enumerate(tw.labels) if lab[0]=='phi6']
print('CONTROL lower residual max',max(abs(r[i]) for i,lab in enumerate(tw.labels) if lab[0]!='phi6'),flush=True)
print('Phi6 max',max(abs(r[i]) for i in inds),flush=True)
for i in inds:
    if tw.labels[i][2]<=3:print(tw.labels[i],str(r[i]),flush=True)
for j in range(tw.sl['c4'].start,tw.sl['c4'].stop):
    if not tw.free[j]:continue
    xx=xf.copy();xx[j]+=Decimal(1);rr,_=tw.residual(xx)
    print('c4 direction',j-tw.sl['c4'].start,'maxPhi6change',max(abs(rr[i]-r[i]) for i in inds),flush=True)
for nm in ('c5','j5'):
    xx=xf.copy()
    for j in range(tw.sl[nm].start,tw.sl[nm].stop):
        if tw.free[j]:xx[j]+=Decimal(1)
    rr,_=tw.residual(xx)
    print(nm,'maxPhi6change',max(abs(rr[i]-r[i]) for i in inds),flush=True)
