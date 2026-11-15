"""Independent high-precision point/AD inclusion check for regularization."""
import json,time
from decimal import Decimal
import numpy as np
from arb_tower import ArbTower
from decimal_tower import DecimalTower

data=json.load(open('swarm/X1/runs/decimal_N4_K18_pl1_s22_infl.json'))
x=np.array([Decimal(v) for v in data['xf']],dtype=object)
a=ArbTower(4,18,True,True,digits=140)
rng=np.random.default_rng(47);D=np.zeros((a.nfull,3),dtype=int)
D[a.ifree]=rng.integers(-3,4,(len(a.ifree),3))
t=time.monotonic();r,J=a.residual(x,D)
b=DecimalTower(4,18,True,True,digits=210);rr,JJ=b.residual(x,D)
for i in range(len(r)):
    assert a.r.scalar(str(rr[i])) in r[i],('value',i)
    for j in range(3):assert a.r.scalar(str(JJ[i,j])) in J[i,j],('derivative',i,j)
print('INFLECTION ARB INCLUSION PASS',dict(rows=len(r),directions=3,
    digits=140,reference_digits=210,seconds=time.monotonic()-t),flush=True)
