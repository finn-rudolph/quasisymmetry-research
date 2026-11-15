"""Exact map and Phi covariance under r_old=r+a*r**3."""
import sys,json
sys.path.insert(0,'swarm/X1')
import numpy as np
from exact_tower import Tower,harms

def transform(tw,x,a):
 y=x.copy();p=tw.p
 def embed(src,dst):
  h1=harms(src,kmin=1);h2=harms(dst,kmin=1)
  out=np.zeros(len(h2))
  for j,h in enumerate(h1):out[h2.index(h)]=x[tw.sl[f'c{src}']][j]
  return out
 y[tw.sl['g4']]+=2*a*x[tw.sl['g2']]
 y[tw.sl['P3']]+=4*a*x[tw.sl['P1']]
 y[tw.sl['lam4']]+=2*a*x[tw.sl['lam2']]
 y[tw.sl['j3']]+=4*a*x[tw.sl['j1']]
 y[tw.sl['j5']]+=6*a*x[tw.sl['j3']]+3*a*a*x[tw.sl['j1']]
 y[tw.sl['c3'].start+harms(3,kmin=1).index((1,'s'))]-=a
 y[tw.sl['c4']]+=2*a*embed(2,4)
 y[tw.sl['c5']]+=3*a*embed(3,5)
 return y%p if p else y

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
