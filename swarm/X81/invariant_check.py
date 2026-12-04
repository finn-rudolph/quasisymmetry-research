"""Exact unrestricted ordinary-jet check for both invariant Killing sources."""
from sympy import symbols,cancel

R,q,r,I,Ip,p,alpha,beta=symbols('R q r I Ip p alpha beta')
A,Z,ax,ay,axx,axy,ayy,zxx=symbols('A Z ax ay axx axy ayy zxx')
xx,xy=symbols('xx xy')
yy=q/R-xx-I*Ip-R**2*p
zy=-ax-A/R-alpha
zxy=-axx-ax/R+A/R**2
zyy=-axy-ay/R
H=(r*r*ax+q*q*zy-I*I*(A/R+alpha))/(q*r)
zx=H-ay
F=(q*q+r*r+I*I)/R**2
T=q*H-2*r*ax
U=-r*H+2*q*zy
Ty=xy*H+q*(ayy+zxy)-2*yy*ax-2*r*axy
Ux=-xy*H-r*(axy+zxx)+2*xx*zy+2*q*zxy
curl=Ty-Ux+U/R-Ip*(r*T-q*U)/I-2*beta*I/R**2
jac=(q*(axx+ayy-ax/R)+r*(zxx+zyy-zx/R)+2*(ax*xx+H*xy+zy*yy)
     -A*q/R**2-2*R*A*p)
assert not cancel(curl-jac+2*alpha*R**2*p+2*beta*I/R**2)
u=A*q+Z*r
ux=ax*q+A*xx+zx*r+Z*xy
uy=ay*q+A*xy+zy*r+Z*yy
Fx=2*(I*Ip*q+q*xx+r*xy)/R**2-2*F/R
Fy=2*(I*Ip*r+q*xy+r*yy)/R**2
assert not cancel(A*Fx+Z*Fy-2*(I*Ip*u+q*ux+r*uy)/R**2-2*alpha*F)
print('Jacobi forcing and xi F verified symbolically with alpha and beta free')
