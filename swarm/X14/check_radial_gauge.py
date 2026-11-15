"""Exact map and Phi covariance under r_old=r+a*r**3."""
import sys,json
sys.path.insert(0,'swarm/X1')
import numpy as np
from exact_tower import Tower
from radial_gauge import transform

for p in [65537,786433]:
 for K in [16,30]:
  tw=Tower(5,K,p,True);x=tw.random(14);a=7;y=transform(tw,x,a)
  b=tw.build(x);c=tw.build(y)
  for n in range(1,6):
   for j in range(3):
    expected=b['X'][n][j]
    if n>=3:expected=expected+(n-2)*a*b['X'][n-2][j]
    z=c['X'][n][j]-expected
    assert np.all(z.c[:,:z.v+1]==0),(p,K,'X',n,j)
  for n in range(2,7):
   P=tw.phi(n,b['X'],b['Xt'],b['Xz']).ds()
   if n>=4:P=P+(n)*a*tw.phi(n-2,b['X'],b['Xt'],b['Xz']).ds()
   if n>=6:P=P+3*a*a*tw.phi(n-4,b['X'],b['Xt'],b['Xz']).ds()
   Q=tw.phi(n,c['X'],c['Xt'],c['Xz']).ds()-P
   # Q at n transforms with multiplier n*a for the r^(n-1) coefficient.
   assert np.all(Q.c[:,:Q.v+1]==0),(p,K,'Q',n)
  print(json.dumps(dict(p=p,K=K,status='PASS')),flush=True)
