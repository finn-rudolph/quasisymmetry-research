"""Checks in oriented coordinates (s,theta,phi), with volume H and H B^theta=1."""
from sympy import symbols, Function, Matrix, I, diff, simplify, factor
def check(tag,expr):
    if simplify(expr)!=0:
        print(tag,'FAILED',factor(expr))
        raise SystemExit(3)
    print(tag,'= 0')
s,x,y=symbols('s x y',real=True)
n,m=symbols('n m',integer=True,nonzero=True)
I0,P,q,H,h,U,vt,vp,ys,yt,yp,R,S,W=(Function(a)(s) for a in 'I P q H h U vt vp ys yt yp R S W'.split())
B=Matrix([0,1,q])/H
J=I0*B-Matrix([0,0,P])
b=Matrix([U,vt,vp])/H
j=Matrix([ys,yt,yp])/H
force=H*(J.cross(b)+j.cross(B))
check('background pressure',(H*J.cross(B))[0]-P)
check('pressure phi row',H*force[2]-I*n*H*P*h-S-(ys-I0*U-I*n*H*P*h-S))
yt_expr=I0*vt+W
yp_expr=I0*vp+q*W+P*H*vt-H*diff(P*h,s)+R
ys_expr=I0*U+I*n*P*H*h+S
check('pressure radial row',(H*(force[0]-diff(P*h,s))+R).subs({yt:yt_expr,yp:yp_expr}))
vt_theta=-diff(U,s)-I*n*vp
DW=-diff(I0,s)*U-I*n*P*(diff(H,s)*h+H*vt)-diff(S,s)-I*n*R
check('divergence of prescribed curl',diff(ys_expr,s)+I0*vt_theta+(DW-I*n*q*W)+I*n*yp_expr)
check('h radial derivative cancels',yp_expr+diff(P*H*h,s)-(I0*vp+q*W+P*(H*vt+diff(H,s)*h)+R))
check('radial curl constraint derivative', 
    -I*n*yp_expr-(I0*vt_theta+DW-I*n*q*W)-diff(ys_expr,s))
A,C,D,E,p=symbols('A C D E p')
R0=Matrix([[-p*D,A],[p*E-p**2*C,p*D]])
check('resonance eigenvalue square', (R0*R0)[0,0]-(p*A*E-p**2*(A*C-D**2)))
u,t,z,eta,q0,dp=symbols('u t z eta q0 dp',nonzero=True)
Al=(1+1/(2*t))/z
Dl=-1/(2*t*z**2)
Cl=1/(2*t*z**3)
El=(2*z+p)/((1+2*t)*z**3)
check('limiting pressure sign',p*Al*El-p**2*(Al*Cl-Dl**2)-p/(t*z**3))
# In a circular meridional plane at arbitrary mu and Z, compare the
# leading singular coefficients with the cylinder equations.
L=1+2*t*u**2
A0=(1+1/(2*t*u**2))/(u*z)
D0=-1/(2*t*u**3*z**2)
C0=1/(2*t*u**3*z**3)
zt=-(2*u**2*z+p*u)/L
E0=-zt/(u**2*z**3)
chi2=p*A0*E0-p**2*(A0*C0-D0**2)
# r, t=r^2/2, s=Psi, P=dp/dPsi, s_r=r mu Z, delta=(1/mu-1/mu_s).
gs=2*u**2*(2*t)*p/L # Newcomb pressure coefficient in g/(ds/dr)
f0=(2*t)**2*u**5*z**3/L # coefficient of delta^2 in f*(ds/dr)
check('pressure versus Newcomb',chi2-gs/f0)
fs_lam_t=-4*u**3/L**2
check('force-free versus Newcomb', -fs_lam_t/(u*z)*A0 - 4*u/(L*2*t*u**2*z**2))
# Cauchy construction, radial GS with pressure p/Psi constant.
mu,Z=Function('mu')(t),Function('Z')(t)
Zt=-(2*mu*(mu+t*mu.diff(t))*Z+p*mu)/(1+2*t*mu**2)
check('cylindrical Grad-Shafranov pressure balance',
      (2*mu*Z+2*t*(mu*Z).diff(t)+Z.diff(t)/mu+p).subs(Z.diff(t),Zt))
Psi=Function('Psi')(x,y)
Zp=Function('Zp')(Psi)
H0=1+eta*x
b1=Matrix([-Psi.diff(y)/H0,Psi.diff(x)/H0,Zp])
curl=Matrix([b1[2].diff(y),-b1[2].diff(x),b1[1].diff(x)-b1[0].diff(y)])/H0
cyl=Matrix([b1[0],b1[1],b1[2]/H0**2])
check('curved div', (H0*cyl[0]).diff(x)+(H0*cyl[1]).diff(y))
# Use chain rule with independent symbol for profile derivative.
zarg=symbols('zarg')
Zder=Function('Zp')(zarg).diff(zarg).subs(zarg,Psi)
gsres=Psi.diff(x,2)+Psi.diff(y,2)-eta*Psi.diff(x)/H0+Zp*Zder+p*H0**2
for i in range(3):
    check('curved curl row '+str(i), (curl+Zder*cyl+Matrix([0,0,p-gsres/H0**2]))[i])
