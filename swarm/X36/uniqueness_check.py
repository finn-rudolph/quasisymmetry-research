"""Exact checks of the leading normal induction in pressure_uniqueness.md."""
import sympy as s
eta,zeta=s.symbols('eta zeta', real=True)
b0,px,Fx,C,Q,a,d=s.symbols('b0 px Fx C Q a d', real=True, nonzero=True)
D=lambda f:-px*s.diff(f,eta)+C*s.diff(f,zeta)
Lap=lambda f:s.diff(f,eta,2)+s.diff(f,zeta,2)
for m in range(3,8):
    power=s.expand((eta+s.I*zeta)**(m+1))
    chi=a*s.re(power).expand()+d*s.im(power).expand()
    q=Q*eta**m
    by=s.diff(chi,eta)
    bz=s.diff(chi,zeta)-q/b0
    assert s.expand(Lap(chi))==0
    assert s.expand(s.diff(bz,eta)-s.diff(by,zeta)+s.diff(q,eta)/b0)==0
    assert s.expand(s.diff(by,eta)+s.diff(bz,zeta))==0
    qs=2*D(bz)+Fx*s.diff(q,eta)/b0
    assert s.expand(Lap(qs)-(2*px+Fx)*s.diff(q,eta,3)/b0)==0
    print('normal degree',m,': curl/div/QS-Laplacian EXACT ZERO',flush=True)
print('ALL_PRESSURE_UNIQUENESS_IDENTITIES_PASS',flush=True)
