"""Exact high-z pure-gauge extension algebra in Cartesian coordinates.

Normalize B0=e_z, acceleration a=(1,0,d); impose a.zeta0=0.
Only terms that can affect the z^3,z^4 Raychaudhuri residual are retained.
"""
import sympy as s
import time
start=time.time()
x,y,z=s.symbols('x y z');r=(x,y,z)
A,B,C,c1,c2,d=s.symbols('A B C c1 c2 d', nonzero=True)
q11,q12,q21,q22,q31,q32,e1,e2,e3=s.symbols('q11 q12 q21 q22 q31 q32 e1 e2 e3')
chi=s.Function('chi')(x,y);eta=s.Function('eta')(x,y)
Wlow=s.Matrix([s.Function(nm)(x,y) for nm in ('W1','W2','f1')])
f=-s.diff(chi,y)/d
v=s.Matrix([s.diff(chi,y),-s.diff(chi,x),f])
M=s.Matrix([[A,B,1],[C,-A-d,0],[c1,c2,d]])
b0=s.Matrix([0,0,1]);b1=M*s.Matrix(r)
b2=z*s.Matrix([q11*x+q12*y,q21*x+q22*y,q31*x+q32*y])+z*z*s.Matrix([e1,e2,e3])
def grad(v):return v.jacobian(r)
def strain(v):return grad(v)+grad(v).T
def directional(b,v):return grad(v)*b
def div(v):return sum(s.diff(v[i],r[i]) for i in range(3))
def ex(v):return v.applyfunc(s.expand) if isinstance(v,s.MatrixBase) else s.expand(v)
def coef(v,k):return v.applyfunc(lambda e:s.expand(e).coeff(z,k)) if isinstance(v,s.MatrixBase) else s.expand(v).coeff(z,k)
def lap(v):return s.diff(v,x,2)+s.diff(v,y,2)
S0=strain(v);g=s.Matrix([s.diff(f,x),s.diff(f,y)])
sv=S0[:2,:2]
u=s.Matrix(list(-(sv*s.Matrix([1,0])+d*g)/2)+[-s.diff(f,x)/2])
V=s.Matrix([f+s.diff(eta,y),-s.diff(eta,x),-(g.dot(b1[:2,0].subs(z,0)))])
v1=z*z*u+z*V+Wlow
S1=strain(v1);sig0=S0*b0;sig1=S1*b0+S0*b1
vz2prime=ex(-b1.dot(S1*b0)-b2.dot(S0*b0)-b1.dot(S0*b1)/2)
vz2=sum(coef(vz2prime,k)*z**(k+1)/(k+1) for k in range(1,5))
L1=directional(b1,sig1)+M.T*sig1+directional(b2,sig0)+grad(b2).T*sig0
vp2second=ex(-s.Matrix([s.diff(vz2prime,x),s.diff(vz2prime,y)])-s.diff(S1*b1+S0*b2,z)[:2,0]-L1[:2,0])
print('max z degree in horizontal second derivative:',max(s.degree(vp2second[i],z) for i in range(2)),flush=True)
vp2=sum((coef(vp2second,k)*z**(k+2)/((k+1)*(k+2)) for k in range(1,4)),s.zeros(2,1))
v2=s.Matrix(list(vp2)+[vz2]);S2=strain(v2)
G=ex(coef(div(v2),3));G4=ex(coef(div(v2),4))
assert ex(u+s.diff(v,x)/2)==s.zeros(3,1)
assert ex(coef(v2,4)-s.diff(v,x,2)/8)==s.zeros(3,1)
L=lap(chi)
Gcompact=(-(A*x+B*y)*s.diff(L,x,y)-(C*x-(A+d)*y)*s.diff(L,y,2)
          +A*(s.diff(chi,y,3)-3*s.diff(chi,x,2,y))-2*B*s.diff(chi,x,y,2)
          +C*(s.diff(chi,x,3)-s.diff(chi,x,y,2))+2*d*s.diff(chi,y,3)
          +((c1+1+2*e3)/d-2*e1)*s.diff(L,y)+2*e2*s.diff(L,x)-s.diff(lap(eta),y))/6
assert ex(G-Gcompact)==0
print('U=-v_x/2; [z^4]v2=v_xx/8; compact G identity: PASS',flush=True)
print('div z^4 =',s.simplify(G4),flush=True)
print('G (div z^3) terms =',len(s.Add.make_args(G)),flush=True)
a0=M*b0;a1=grad(b2)*b0+M*b1
def divmat(H):return s.Matrix([sum(s.diff(H[i,j],r[i]) for i in range(3)) for j in range(3)])
def inner(H,K):return sum(H[i,j]*K[i,j] for i in range(3) for j in range(3))
def cross(H,b,MM):
    return sum(b[j]*MM[k,i]*(s.diff(H[i,j],r[k])-s.diff(H[k,j],r[i])) for i in range(3) for j in range(3) for k in range(3))
R=ex(-a0.dot(divmat(S2))-a1.dot(divmat(S1))
     -inner(s.diff(S2,z),M)-inner(sum((b1[i]*s.diff(S1,r[i]) for i in range(3)),s.zeros(3)),M)
     -inner(s.diff(S1,z),grad(b2))-cross(S2,b0,M)-cross(S1,b1,M)-cross(S1,b0,grad(b2)))
R4=ex(coef(R,4));R3=ex(coef(R,3))
print('R4 =',s.simplify(R4),flush=True)
identity=s.expand(R3+5*s.diff(G,x))
print('R3 + 5 G_x =',identity,flush=True)
print('identity includes arbitrary t-independent W1,W2,f1',flush=True)
assert s.expand(G4)==0 and s.expand(R4)==0 and identity==0
print('seconds',time.time()-start,flush=True)
