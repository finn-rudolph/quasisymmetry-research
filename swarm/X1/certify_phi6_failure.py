"""Exclude c4/c5/j5-only Phi6 extensions of the certified S4 control box.

This is a local no-extension statement for particular lower data, never a
universal nonexistence theorem. Phi6 is affine in c4 by radial weight; c5,j5
are absent by planar_odd_constants.md.
"""
import json
from decimal import Decimal,getcontext
import numpy as np
from flint import arb,ctx
from exact_tower import Tower,harms
from arb_tower import ArbTower
from cached_extension import remap

cert=json.load(open('swarm/X1/runs/certificate_control_K75.json'));assert cert['passed']
data=json.load(open(cert['source']));getcontext().prec=360;ctx.dps=360
old=Tower(data['N'],data['K'],0,True);tw=ArbTower(5,14,True,digits=360)
x=np.array([Decimal(v) for v in data['xf']],dtype=object)
box=np.array([arb(str(v)) for v in x],dtype=object)
ball=tw.r.scalar(['-'+cert['radius'],cert['radius']])
for col in cert['selected_full_columns']:
    sc=max(Decimal(1),abs(x[col]));box[col]+=arb(str(sc))*ball
xx=remap(old,box,tw)
cs=[tw.sl['c4'].start+j for j,h in enumerate(harms(4,kmin=1)) if h[1]=='s']
for i in cs:xx[i]=arb(0)
D=np.zeros((tw.nfull,2));D[cs,np.arange(2)]=1
r,J=tw.residual(xx,D)
rows=[tw.labels.index(('phi6',h,k)) for h in [(2,'s'),(4,'s')] for k in (1,2)]
b=r[rows];a=J[rows,0];c=J[rows,1]
minor=a[0]*(c[1]*b[2]-c[2]*b[1])-c[0]*(a[1]*b[2]-a[2]*b[1])+b[0]*(a[1]*c[2]-a[2]*c[1])
passed=0 not in minor
record=dict(N=5,K=14,source_control_certificate='swarm/X1/runs/certificate_control_K75.json',
    rows=[tw.labels[i] for i in rows],augmented_minor=str(minor),passed=passed,
    scope='No c4,c5,j5-only Phi6 extension for any lower data in the certified S4 box; varying lower data elsewhere remains open.')
with open('swarm/X1/runs/certificate_phi6_failure.json','w') as f:json.dump(record,f,indent=2)
print(json.dumps(record),flush=True)
assert passed
