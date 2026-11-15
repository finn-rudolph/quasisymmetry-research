"""Recover a known S5 zero after large affine-block perturbations."""
import json,time
from decimal import Decimal,getcontext
import numpy as np
from arb_tower import ArbTower
from decimal_tower import DecimalTower
from order4_projection import columns,project_order4
getcontext().prec=160
data=json.load(open('swarm/X1/runs/decimal_N5_K14_pl1_s41.json'))
tw=ArbTower(5,14,True,digits=190);x=np.array([Decimal(v) for v in data['xf']],dtype=object)
idx=columns(tw);start=time.monotonic();x[idx]+=np.array([Decimal((j+1)*10**8) for j in range(len(idx))],dtype=object)
initial,_=tw.residual(x);weights=np.array([Decimal(1)/max(Decimal(1),Decimal(v.abs_upper().str(165,radius=False,more=True))) for v in initial],dtype=object)
r=project_order4(tw,x,weights,160)
direct=DecimalTower(5,14,True,digits=240);rr,_=direct.residual(x)
assert max(abs(v) for v in rr)<Decimal('1e-90')
assert max(abs(a-b) for a,b in zip(r,rr))<Decimal('1e-140')
print('AFFINE ORDER4 PROJECTION PASS',dict(rawmax=str(max(abs(v) for v in rr)),seconds=time.monotonic()-start),flush=True)
