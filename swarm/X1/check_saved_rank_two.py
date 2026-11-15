"""Leading rank-two invariant on a saved point or its certified existence box."""
import sys,json
from decimal import Decimal,getcontext
import numpy as np
from arb_tower import ArbTower
from exact_tower import Tower
from cached_extension import remap
getcontext().prec=320
data=json.load(open(sys.argv[1]));infl=data.get('infl',False)
old=Tower(data['N'],data['K'],0,True,infl);tw=ArbTower(4,14,True,infl,digits=300)
x=np.array([tw.r.scalar(v) for v in data['xf']],dtype=object)
scope='numerical center'
if len(sys.argv)>2:
    cert=json.load(open(sys.argv[2]));assert cert['passed'] and cert['source']==sys.argv[1]
    ball=tw.r.scalar(['-'+cert['radius'],cert['radius']])
    for i in cert['selected_full_columns']:
        scale=max(Decimal(1),Decimal(data['xf'][i]).copy_abs());x[i]+=tw.r.scalar(scale)*ball
    scope='entire certified existence box'
x=remap(old,x,tw);B=tw.build(x)
F0=B['sig']*B['sig'];lam2=B['lam'][2];F2=tw.Emean(2,B['Xt'])+2*lam2*F0
H=2*(F2*F0.ds().ds()-F0.ds()*F2.ds()-lam2*F0.ds()*F0.ds())
print('RANK TWO',dict(source=sys.argv[1],scope=scope,H0=str(H.c[0,0]),nonzero=0 not in H.c[0,0]),flush=True)
