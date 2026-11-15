"""A raw-coordinate neighborhood exclusion, allowing all planar lower data.
The two c4 constants and all c5,j5 are arbitrary. No universal claim follows.
"""
import json,time
from decimal import Decimal,getcontext,localcontext,ROUND_CEILING
import numpy as np
from flint import arb
from exact_tower import Tower,harms
from arb_tower import ArbTower
from cached_extension import remap

cert=json.load(open('swarm/X1/runs/certificate_control_K75.json'));assert cert['passed']
data=json.load(open(cert['source']));getcontext().prec=200
old=Tower(4,data['K'],0,True);tw=ArbTower(5,14,True,digits=200)
x=np.array([Decimal(v) for v in data['xf']],dtype=object)
center=remap(old,np.array([arb(str(v)) for v in x],dtype=object),tw)
cs=[tw.sl['c4'].start+j for j,h in enumerate(harms(4,kmin=1)) if h[1]=='s']
excluded=set(cs)|set(range(tw.sl['c5'].start,tw.sl['c5'].stop))|{tw.sl['j5'].start}
vary=[int(i) for i in tw.ifree if i not in excluded]
relevant_old=set()
for name,sl in old.sl.items():
    if name not in tw.sl:continue
    ns=tw.sl[name]
    for j in range(min(sl.stop-sl.start,ns.stop-ns.start)):
        if ns.start+j in vary:relevant_old.add(sl.start+j)
D=np.zeros((tw.nfull,2));D[cs,np.arange(2)]=1
records=[];start=time.monotonic()
for radius in ('1e-20','1e-16','1e-12','1e-10','1e-8','1e-6','1e-4','1e-3','1e-2','1e-1'):
    box=center.copy();ball=tw.r.scalar(['-'+radius,radius])
    for i in vary:box[i]+=ball
    for i in cs:box[i]=arb(0)
    r,J=tw.residual(box,D)
    rows=[tw.labels.index(('phi6',h,k)) for h,k in [((2,'s'),1),((2,'s'),2),((4,'s'),1)]]
    b=r[rows];a=J[rows,0];c=J[rows,1]
    left=[a[1]*c[2]-a[2]*c[1],a[2]*c[0]-a[0]*c[2],a[0]*c[1]-a[1]*c[0]]
    minor=sum(v*w for v,w in zip(left,b));passed=0 not in minor
    upper=sum(v.abs_upper() for v in left).abs_upper()
    lower=(minor.abs_lower()/upper).lower() if passed else arb(0)
    # Enclose the projection of the certified S4 box onto the lower
    # coordinates actually used here; c4 is arbitrary and needs no bound.
    with localcontext() as dctx:
        dctx.rounding=ROUND_CEILING
        old_displacement=max(max(Decimal(1),x[i].copy_abs())*Decimal(cert['radius']) for i in cert['selected_full_columns'] if i in relevant_old)
    contains=old_displacement<Decimal(radius)
    record=dict(radius=radius,passed=passed,minor=str(minor),residual_lower_bound=str(lower),
        minor_lower_binary=[str(v) for v in minor.lower().man_exp()],
        minor_upper_binary=[str(v) for v in minor.upper().man_exp()],
        residual_lower_bound_binary=[str(v) for v in lower.man_exp()],
        contains_certified_S4_box=contains,seconds=time.monotonic()-start)
    records.append(record);print(json.dumps(record),flush=True)
    if not passed:break
with open('swarm/X1/runs/certificate_phi6_neighborhood.json','w') as f:
    json.dump(dict(source=cert['source'],digits=200,N=5,K=14,sig0_fixed='1',
        varying_full_columns=vary,unrestricted_c4_columns=cs,
        rows=[tw.labels[i] for i in rows],trials=records),f,indent=2)
