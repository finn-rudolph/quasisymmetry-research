"""Normalize a saved planar S5 checkpoint; does not assert a zero."""
import sys,json,time
from decimal import Decimal
import numpy as np
from decimal_tower import DecimalTower
from order2_gauge import normalize_order2

source,out=sys.argv[1:3];assert out.startswith('swarm/X1/runs/') and out!=source
data=json.load(open(source));assert data['N']==5 and data['planar'] and not data.get('infl',False)
digits=max(220,data.get('digits',140));tw=DecimalTower(5,data['K'],True,digits=digits)
x=np.array([Decimal(v) for v in data['xf']],dtype=object);before,_=tw.residual(x)
y,info=normalize_order2(tw,x);after,_=tw.residual(y)
record=dict(N=5,K=tw.K,planar=True,infl=False,digits=digits,source=source,
    status='coordinate_transformed_checkpoint_not_a_zero',order2_fixed=True,
    rawmax=str(max(abs(v) for v in after)),old_rawmax=str(max(abs(v) for v in before)),
    transformation={key:str(info[key]) for key in ('a','b','d','e')},xf=[str(v) for v in y])
with open(out,'w') as f:json.dump(record,f,indent=2)
print('ORDER2 NORMALIZED CHECKPOINT',dict(output=out,old_rawmax=record['old_rawmax'],
    rawmax=record['rawmax'],transformation=record['transformation']),flush=True)
