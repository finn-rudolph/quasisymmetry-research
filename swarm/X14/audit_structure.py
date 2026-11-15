"""Exact sampled symbol and tail ranks; no solution-set rank claim."""
import sys,json,time
sys.path.insert(0,'swarm/X1')
import numpy as np
from exact_tower import Tower
from operator_jacobian import operator_jacobian,differential_orders
from rank_mod import rankmod
start=time.monotonic();results=[]
for p in [65537,786433]:
 for K in [16,20,24,30]:
  tw=Tower(5,K,p,True);x=tw.random(14)
  r,J=operator_jacobian(tw,x,orders=differential_orders(tw))
  functions=['sig','kap','g2','g4']
  orders={};symbols={}
  for (tag,h,nm),a in tw.operator_coeffs.items():
   nz=np.flatnonzero(np.any(a!=0,axis=1))
   if len(nz):orders[f'{tag}:{h}:{nm}']=int(max(nz))
  ranks=[]
  for cutoff in [0,2,4,6,8,10,12]:
   ix=[j for j,c in enumerate(tw.ifree) if any(tw.sl[nm].start+cutoff<=c<tw.sl[nm].stop for nm in functions)]
   ranks.append([cutoff,len(ix),rankmod(J[:,ix],p),rankmod(np.column_stack([J[:,ix],r]),p)])
  out=dict(p=p,K=K,rows=len(r),cols=tw.nx,rank=rankmod(J,p),zero_columns=int(np.count_nonzero(~np.any(J,axis=0))),orders=orders,tail_ranks=ranks)
  results.append(out);print(json.dumps(out),flush=True)
json.dump(results,open('swarm/X14/runs/structure.json','w'),indent=2)
print('END',time.monotonic()-start,flush=True)
