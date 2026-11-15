"""Exact symbolic verification of the new axisymmetric k^2=1/11 mode."""
import json
from pathlib import Path
import sympy as s
r,c,k=s.symbols('rho c k',real=True,nonzero=True)
q=1-c*c;m=r*r*q
Dt=lambda x:s.expand(q*s.diff(x,c))
P=s.Rational(4,5)*r**3*c*q
Q=r*r*q
V=k*r*r*(4-11*q)/5
A=2*P/r-2*c*Q
raw=[s.diff(P,r)+2*P/r+Dt(Q)-2*c*Q,
     k*(Dt(P)/m+s.diff(Q,r))+s.diff(V,r),
     k*(A+2*Dt(Q))+Dt(V),
     k*Dt(V)+A]
res=[s.factor(x) for x in raw]
reduced=[s.factor(x.subs(k**2,s.Rational(1,11))) for x in res]
h=s.factor(k*Q+V)
R,z=s.symbols('R z',positive=True)
hcart=2*k*(2*z*z-R*R)/5
lap=s.simplify(s.diff(hcart,R,2)+s.diff(hcart,R)/R+s.diff(hcart,z,2))
F=(1+k*k)/R**2
rho=s.sqrt(R*R+z*z)
G=2*k*(1+k*k)*z/(R**4*rho)
W=s.simplify(-s.diff(F,R)*s.diff(G,z)/R)
expected=4*k*(1+k*k)**2/(R**6*rho**3)
assert all(x==0 for x in reduced),reduced
assert lap==0 and s.simplify(W-expected)==0
out={'residuals_before_k2_substitution':[str(x) for x in res], 'residuals_after_k2_substitution':[str(x) for x in reduced], 'contraction_spherical':str(h),'contraction_cylindrical':str(hcart), 'laplacian_h':str(lap),'W':str(s.factor(W)), 'passed':True}
p=Path('swarm/X19/runs');p.mkdir(exist_ok=True)
(p/'profiles_resonance.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
