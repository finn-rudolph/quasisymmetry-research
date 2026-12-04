"""Jacobi identity with variable angular twist and exact reduction of the prolonged scalar symbol."""
import sympy as s
R,q,r,I,Ip,p,th,tx,ty=s.symbols('R q r I Ip p th tx ty',nonzero=True)
A,Z,ax,ay,axx,axy,ayy,zxx=s.symbols('A Z ax ay axx axy ayy zxx')
xx,xy=s.symbols('xx xy')
yy=q/R-xx-I*Ip-R**2*p
zy=-ax-A/R-th
zxy=-axx-ax/R+A/R**2-tx
zyy=-axy-ay/R-ty
H=(r*r*ax+q*q*zy-I*I*(A/R+th))/(q*r)
zx=H-ay
T=q*H-2*r*ax;U=-r*H+2*q*zy
Ty=xy*H+q*(ayy+zxy)-2*yy*ax-2*r*axy
Ux=-xy*H-r*(axy+zxx)+2*xx*zy+2*q*zxy
c=Ty-Ux+U/R-Ip*(r*T-q*U)/I
jac=(q*(axx+ayy-ax/R)+r*(zxx+zyy-zx/R)+2*(ax*xx+H*xy+zy*yy)-A*q/R**2-2*R*A*p)
assert not s.cancel(c-jac+2*th*R**2*p-q*tx-r*ty)
K,L,S=s.symbols('K L S',nonzero=True)
K0=K*S/(I*R);F=(I**2+S)/R**2
v=s.symbols('v')
hn=-K0*v;hp=0
unn=R**2*(1+2*L*F*K0)*v/2;unp=0;upp=-R**2*v/2
assert not s.cancel(2*unn/R**2+2*L*F*hn-v)
assert not s.cancel((unn+upp)/S+L*hn-L*I*K*v/R)
zr,zz=s.symbols('zr zz')
n=s.Matrix([q,r]);perp=s.Matrix([r,-q]);zeta=s.Matrix([zr,zz])
three=s.Matrix([q*(r*zz-q*zr)-2*r*r*zr, -r*(r*zz-q*zr)-2*q*q*zz])
assert all(s.expand(z)==0 for z in three-(n*n.T-2*(q*q+r*r)*s.eye(2))*zeta)
print('Jacobi forcing with variable angular twist, full twist symbol and its one free second-order slot verified')
print('PASS')
