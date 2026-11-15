"""Compare independently generated exact Laurent equations to X1's Taylor tower."""
import sys,json,math
sys.path.insert(0,'swarm/X1')
import numpy as np
import sympy as s
from exact_tower import Tower,harms
D=json.load(open('swarm/X14/runs/selfsimilar_equations.json'))
for p in [65537,786433]:
 for K in [16,30]:
  tw=Tower(5,K,p,False);x=np.zeros(tw.nfull)
  constants=[2,3,5,7,11] # g,h,P,k,j, all nonzero
  g,h,P,k,j=constants
  x[tw.sl['sig']]=[(-1)**d%p for d in range(K+1)]
  x[tw.sl['kap'].start]=k;x[tw.sl['j1'].start]=j;x[tw.sl['P1'].start]=P
  x[tw.sl['g2'].start:tw.sl['g2'].start+3]=[g,2*g,g]
  x[tw.sl['g4'].start:tw.sl['g4'].start+5]=[h,4*h,6*h,4*h,h]
  B=tw.build(x)
  for n in range(2,7):
   hh=harms(n,kmax=n-2)
   Q=tw.project(tw.phi(n,B['X'],B['Xt'],B['Xz']).ds(),hh)
   expected=np.zeros(Q.c.shape,dtype=np.int64)
   for m,c in D[f'phi{n}']:
    if m[1]<=0:continue
    v=s.simplify(2*s.I*s.sympify(c));num,den=v.as_numer_denom()
    value=int(num)*pow(int(den),-1,p)%p
    for b,e in zip(constants,m[2:]):value=value*pow(b,e,p)%p
    idx=hh.index((m[1],'s'))
    assert m[0]>=0
    for deg in range(min(m[0],K)+1):expected[idx,deg]=(expected[idx,deg]+value*math.comb(m[0],deg))%p
   assert np.array_equal(Q.c[:,:Q.v+1],expected[:,:Q.v+1]),(p,K,n)
  print(json.dumps(dict(p=p,K=K,status='PASS all general Phi2..Phi6')),flush=True)
