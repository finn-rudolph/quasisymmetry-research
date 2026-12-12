"""Symbolic two-row Schur coefficient and QH pressure stress pairing."""
import sympy as s
I=s.I
K,m,x,y,a,b=s.symbols("K m x y a b", nonzero=True)
X=s.Matrix([x,y])
A=s.Matrix([a,b])
J=s.Matrix([[0,-1],[1,0]])
eye=s.eye(2)
mu=m*K
W=(-I*mu*eye-J)*A
S=s.Matrix([[a/2,b],[b,-a/2]])
C=S+a/2*eye
M=C*J-J*C-I*mu*C
p=I*m*(W+2*J*A)
s0=4*K**2
M1=s.Matrix([[-2*x,-2*y],[-2*y,0]])
Y=W+s0*M*X
al=-K*a+s0*p.dot(X)
def low(expr,d):
    return s.series(expr,K,0,d+1).removeO().expand()
def check(expr,d):
    for z in list(expr) if isinstance(expr,s.MatrixBase) else [expr]:
        assert low(z,d)==0, low(z,d)
gu=s.Matrix([-s0*y,2-s0*x])
Z=(1-2*s0*x)*al-K*gu.dot(Y)
zXi=I*a/m-2*K*b
LL=(eye+s0*M1)*Y+K*gu*al
check(Y.jacobian(X).trace()+I*m*s0*Z,3)
check(LL[1].diff(x)-LL[0].diff(y)-2*I*m*s0*zXi,3)
check(p-I*m*(LL+2*J*(A+s0*C*X)),1)
# Squared speed gradient term using the meridional metric and radius.
R=1+s0*x-s0**2*(x*x/2+y*y)
F=K**2/R**2+s0**2*(J*X).dot((eye+s0*M1)*J*X)
trace=s.Matrix([F.diff(x),F.diff(y)]).dot(A+s0*C*X)/(2*s0**2)+(J*X).dot(LL)-K*al/s0
check(trace-(1-m*m)*K**2*A.dot(X),2)
print("Exact small-K disk bulk residuals and whole trace Schur complement through K^2 passed")
# The boundary coefficient of the stress projection in the QH branch.
# At (j,n)=(-3,1) use Fourier coefficients (Y_r,Y_s)=(1,5i).
# Shift by (1,1) through the meridional frame. Differentiate in s.
coef=-2*I*(1/(2*I)+5*I/2)
assert coef==4
print("j=-3 transfer into area (-2,2) =",coef)

