"""Exact check via helical flux, without dividing the acceleration equations by F."""
from sympy import Function, symbols, diff, cancel, expand, I, factor
r,a,j = symbols('r a j', positive=True)
d,Z,xi = (Function(n)(r) for n in ('d','Z','xi'))
T=r*(a+d)*Z
K=1+a*a*r*r
A=r/K
z=r*Z*d
G=-a*r*T-Z
pr=-(T*diff(T,r)+T**2/r+Z*diff(Z,r))
def check(tag, expr):
    top=cancel(expr).as_numer_denom()[0]
    if expand(top)!=0:
        print(tag,'FAILED',factor(top))
        raise SystemExit(3)
    print(tag,'= 0')
Q=pr/z+G*diff(G,r)/(K*z)-2*a*G/K**2
check('base helical flux residual',diff(A*z,r)+r*Q)
Qr=-diff(K,r)*G*diff(G,r)/(K**2*z)+4*a*diff(K,r)*G/K**3
g=z*((diff(A,r)*z).diff(r)+z/r+Q+r*Qr)
g1=a*a*(2*r*r*pr/K+r**3*Z**2*((a*a*r*r-1)*d*d-4*a*d)/K**2)
check('g from helical flux minus proposed g',g-g1)
zxi=z*xi
f=A*z*z
gj=g1+(j*j-1)*z*z/r
# Test in physical components as well.
u=I*j*zxi/r
b=(-diff(zxi,r)+a*r*diff(G,r)*xi)/K
c=(a*r*diff(zxi,r)+diff(G,r)*xi)/K
q=-pr*xi
phi=q+T*b+Z*c
check('divergence',diff(r*u,r)/r+I*j*(b/r-a*c))
check('theta force',I*j*z*b/r+u*(diff(T,r)+T/r)-I*j*phi/r)
check('axial force',I*j*z*c/r+u*diff(Z,r)+I*j*a*phi)
check('r times radial force minus marginal equation',
      r*(I*j*z*u/r-2*T*b/r-diff(phi,r))-diff(f*diff(xi,r),r)+gj*xi)
check('s=r^2/2 label tangency',I*j*z/r*(-r*xi)+r*u)
