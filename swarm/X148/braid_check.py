"""Exact jet algebra for braids.md, independent differentiation in Cartesian coordinates."""
import sympy as s
I=s.I
K,M,x,y,h=s.symbols("K M x y h", real=True)
m=M/K
A=s.Matrix([-2*I*M,1,0])
R=1+h**2+x-x*x/2-y*y
z=y
u=2*y-x*y
q=s.symbols("Z")
Y=s.Matrix([x,y,q])
G=s.Matrix([R,z,q+K*u]).jacobian(Y)
metric=G.T*s.diag(1,1,R*R)*G
V=s.Matrix([-y,x,-K])
b=(1-2*h*h+3*(x**2+y**2))*V
F=b.dot(metric*b)
w=-I*M*(1-2*h*h+3*(x**2+y**2))*A-b.jacobian(Y)*A
cov=metric*w
vals={x:0,y:0,h:0}
def jet(f):
    return f.subs(vals)
def check(f):
    for v in list(f) if isinstance(f,s.MatrixBase) else [f]:
        assert s.cancel(v)==0,s.factor(v)
def curl(F):
    return s.Matrix([s.diff(F[2],y)-I*m*F[1],I*m*F[0]-s.diff(F[2],x),
                     s.diff(F[1],x)-s.diff(F[0],y)])
g=jet(curl(cov)-2*I*m*A)
tau=s.Matrix([-g[1],g[0]])
check(K*tau-s.Matrix([I*M*(1+2*M**2-9*K**2),5*K**2+(6*K**2-3)*M**2]))
omega=s.cancel((g[2]-2*K*tau[0])/2)
check(omega+2*I*M**3)
trial=A.dot(s.Matrix([F.diff(x),F.diff(y),0]))/2+b.dot(cov)
check(jet(trial))
grad=s.Matrix([jet(trial.diff(x)),jet(trial.diff(y))])+K*tau
check(grad-s.Matrix([I*M*(2*M**2-4*K**2), 2*K**2+(4*K**2-1)*M**2]))
print("Exact axis, curl, correction skew and mixed trial jet passed")
Tminus=s.Matrix([1,-I])*s.Matrix([[1,-I]])
J=s.Matrix([[0,-1],[1,0]])
f=-2*K*s.Matrix([0,1])*tau.T
a=s.Matrix([[1,I]])*f*s.Matrix([1,I])/4
proj=omega*J+a[0]/2*Tminus
disp=omega*J/(-I*M)+a[0]/2*Tminus/(-I*(M+2))
check(disp*J-J*disp-I*M*disp-proj)
coef=(s.Matrix([[1,I]])*(grad+K**2*disp[0,:].T))[0]/2
target=I/2*(M**2*(2*M-1)+2*K**2*(M-1)**2)+I*K**2/(4*(M+2))*(K**2*(6*M**2-9*M+5)+M*(M-1)*(2*M-1))
check(coef-target)
print("Exact negative polarization and corrected coefficient (8) passed")

