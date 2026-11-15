"""Small enclosure/timing test before attempting a contraction certificate."""
import json,time,os
from decimal import Decimal
import numpy as np
from interval_tower import IntervalTower
from decimal_tower import DecimalTower
from operator_jacobian import operator_jacobian,differential_orders
d=json.load(open('swarm/X1/runs/decimal_N4_K14_pl1_s1.json'))
t=time.monotonic()
if os.environ.get('X1_ARB','0')=='1':
    from arb_tower import ArbTower
    tw=ArbTower(4,14,True,digits=120)
elif os.environ.get('X1_DIRECTED','0')=='1':
    from directed_interval import DirectedTower
    tw=DirectedTower(4,14,True,digits=120)
else:tw=IntervalTower(4,14,True,digits=120)
xf=np.array([tw.r.scalar(v) for v in d['xf']],dtype=object)
r,J=operator_jacobian(tw,xf,orders=differential_orders(tw))
print('INTERVAL seconds',time.monotonic()-t,'shape',J.shape,flush=True)
dt=DecimalTower(4,14,True,digits=180)
rd,Jd=operator_jacobian(dt,np.array([Decimal(v) for v in d['xf']],dtype=object),orders=differential_orders(dt))
assert all(tw.r.scalar(str(v)) in b for b,v in zip(r,rd))
assert all(tw.r.scalar(str(v)) in b for b,v in zip(J.ravel(),Jd.ravel()))
print('PASS: all higher-precision values and Jacobian entries enclosed',flush=True)
