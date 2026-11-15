"""Exact two-part differential operator for Phi3, NOT one Euler polynomial."""
import os,runpy,sympy as s
k,j,m=s.symbols('k j m');values=[[],[]]
for power in [-1,0,1,2,3,4]:
 os.environ.update(X14_ORDER='2',X14_G2_POWER=str(power),X14_OUTPUT=f'swarm/X14/runs/euler_g2_{power}.json')
 R=runpy.run_path('swarm/X14/selfsimilar_exact.py')['results'];co=[0,0]
 for exp,c in R['phi3']:
  if exp[1]!=1 or exp[2]!=1:continue
  assert exp[3]==exp[4]==0
  assert exp[0] in [power-1,power-3]
  idx=[power-1,power-3].index(exp[0])
  co[idx]+=2*s.I*s.sympify(c)*k**exp[5]*j**exp[6]
 for idx,ex in enumerate(co):values[idx].append((power,s.factor(ex)))
 print('OPERATOR_SAMPLE',power,[s.factor(v) for v in co],flush=True)
polys=[s.factor(s.interpolate(v[:4],m)) for v in values]
assert all(s.simplify(poly.subs(m,a)-b)==0 for poly,v in zip(polys,values) for a,b in v)
assert s.simplify(polys[0]-m*(m*m-1)/k**2)==0
assert s.simplify(polys[1]-j*j*k*k*(m-2)*(m*m-1))==0
print('T_POW_M_MINUS_1',polys[0],flush=True)
print('T_POW_M_MINUS_3',polys[1],flush=True)
open('swarm/X14/runs/euler_g2_polynomial.txt','w').write('Two coefficients, multiplying t^(m-1) and t^(m-3):\n'+str(polys)+'\nNot a single indicial polynomial.\n')
