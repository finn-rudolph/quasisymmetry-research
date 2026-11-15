"""Leading dr^dtheta coefficient of d(|B|^2)^d(B.|B|^2 gradient).
The generic control is enclosed on its full certified coefficient box.
"""
import json
from decimal import Decimal,getcontext
import numpy as np
from arb_tower import ArbTower
from exact_tower import Tower
from cached_extension import remap
getcontext().prec=360
cases=[('swarm/X1/runs/decimal_N4_K75_pl1_extended.json',False),('swarm/X1/runs/decimal_N4_K18_pl1_s22_infl.json',True)]
for source,infl in cases:
    d=json.load(open(source));old=Tower(4,d['K'],0,True,infl);tw=ArbTower(4,18,True,infl,digits=320)
    x=np.array([tw.r.scalar(v) for v in d['xf']],dtype=object)
    if not infl:
        cert=json.load(open('swarm/X1/runs/certificate_control_K75.json'));ball=tw.r.scalar(['-'+cert['radius'],cert['radius']])
        for i in cert['selected_full_columns']:
            scale=max(Decimal(1),abs(Decimal(d['xf'][i])));x[i]+=tw.r.scalar(scale)*ball
    x=remap(old,x,tw);B=tw.build(x)
    F0=B['sig']*B['sig'];lam2=B['lam'][2];F2=tw.Emean(2,B['Xt'])+2*lam2*F0
    H=2*(F2*F0.ds().ds()-F0.ds()*F2.ds()-lam2*F0.ds()*F0.ds())
    print('RANK TWO',dict(infl=infl,source=source,H0=str(H.c[0,0]),nonzero=(0 not in H.c[0,0]),scope='certified S4 box' if not infl else 'numerical inflection center'),flush=True)
