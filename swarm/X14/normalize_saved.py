"""Normalize all five proved gauges and check all GENERAL equations."""
import sys,json
sys.path.insert(0,'swarm/X1')
from decimal import Decimal as D
import numpy as np
from decimal_tower import DecimalTower
from order2_gauge import normalize_order2
from radial_gauge import transform
src,out=sys.argv[1:3];data=json.load(open(src));N,K=data['N'],data['K']
tw=DecimalTower(N,K,True,digits=260);x=np.array([D(v) for v in data['xf']],dtype=object)
y,_=normalize_order2(tw,x);a=-y[tw.sl['j3'].start]/(4*y[tw.sl['j1'].start]);y=transform(tw,y,a)
y[tw.sl['j3'].start]=D(0)
gen=DecimalTower(N,K,False,digits=260);res,_=gen.residual(y);raw=max(abs(v) for v in res)
print('NORMALIZED GENERAL CHECK',K,len(res),raw,flush=True)
assert raw<D('1e-90')
data.update(xf=[str(v) for v in y],rawmax=str(raw),normalization_source=src,digits=260)
json.dump(data,open(out,'w'),indent=2)
