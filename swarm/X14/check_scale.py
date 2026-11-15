"""Exact residual and map covariance of local physical similarity."""
import sys,json
sys.path.insert(0,'swarm/X1')
import numpy as np
from exact_tower import Tower
from scale_normalization import scale
for p in [65537,786433]:
 for K in [16,30]:
  tw=Tower(5,K,p,True);x=tw.random(14);q=7;y=scale(tw,x,q)
  r,_,B=tw.residual(x,parts=True);rr,_,C=tw.residual(y,parts=True)
  powers=[pow(q,int(tag[3:])+k-1,p) for tag,h,k in tw.labels]
  assert np.array_equal(rr,(r*np.array(powers))%p)
  for n in range(1,6):
   for j in range(3):
    old,new=B['X'][n][j],C['X'][n][j];v=min(old.v,new.v)
    factor=np.array([pow(q,n+k-1,p) for k in range(v+1)])
    assert np.array_equal(new.c[:,:v+1],(old.c[:,:v+1]*factor)%p)
  print(json.dumps(dict(p=p,K=K,status='PASS map and residual')),flush=True)
