"""Reconstructed Arb Jacobian encloses independent direct Decimal AD."""
import json,time
from decimal import Decimal
import numpy as np
from arb_tower import ArbTower
from decimal_tower import DecimalTower
from inflection_jacobian import inflection_jacobian

data=json.load(open('swarm/X1/runs/decimal_N4_K34_pl1_s27_infl.json'))
x=np.array([Decimal(v) for v in data['xf']],dtype=object)
a=ArbTower(4,34,True,True,digits=100);start=time.monotonic()
r,J=inflection_jacobian(a,x)
rng=np.random.default_rng(125);weights=rng.integers(-3,4,(a.nx,3))
D=np.zeros((a.nfull,3),dtype=int);D[a.ifree]=weights
directions=J@weights
b=DecimalTower(4,34,True,True,digits=180);rr,JJ=b.residual(x,D)
for i in range(len(r)):
    assert a.r.scalar(str(rr[i])) in r[i],('value',i)
    for j in range(3):assert a.r.scalar(str(JJ[i,j])) in directions[i,j],('derivative',i,j)
print('LAURENT OPERATOR ARB INCLUSION PASS',dict(K=34,rows=len(r),directions=3,
    digits=100,reference_digits=180,seconds=time.monotonic()-start),flush=True)
