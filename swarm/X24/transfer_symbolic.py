"""Independent exact-Q first-generation transfer audit. X24, own outputs only."""
import sympy as s
import time
x,y,z=s.symbols('x y z'); X=s.Matrix([x,y,z]); xyz=(x,y,z)
a,b,k,h,d,cp,pxx,pxy,pyy=s.symbols('a b k h d cp pxx pxy pyy')
c=s.Rational(3,4)
A=s.Matrix([[a,b,k],[b-c-d,-a-h,c*h],[k-1,c*h,h]])
P=s.Matrix([[pxx,pxy,-a],[pxy,pyy,-b],[-a,-b,-k]])
p2=(X.dot(P*X))/2
u=s.Matrix([0,-1,c]); ez=s.Matrix([0,0,1]); ex=s.Matrix([1,0,0])
f1=2*A.T*ez
u1=c*A*X+cp*x*ez+(P*X).cross(ez)+ex.cross(A*X)-u*(f1.dot(X))
U=u1.jacobian(X)
S=(U+U.T)/2
H=S-(cp-d)/c*(u*ex.T+ex*u.T)/2
assert all(s.expand(H[i,2])==0 for i in range(3))
assert s.expand(s.trace(H))==0
lap=lambda f: sum(s.diff(f,q,2) for q in xyz)
D=lambda f: -s.diff(f,y)+c*s.diff(f,z)
grad=lambda f:s.Matrix([s.diff(f,q) for q in xyz])
curl=lambda v:s.Matrix([s.diff(v[2],y)-s.diff(v[1],z),s.diff(v[0],z)-s.diff(v[2],x),s.diff(v[1],x)-s.diff(v[0],y)])
contract=lambda A,B:sum(A[i,j]*B[i,j] for i in range(3) for j in range(3))
for n in [5,6]:
  zeta=s.I*s.Rational(5,4)*x+c*y+z
  cases=[('stream%d'%j,s.Integer(0),x**j*y**(n-j),0,0) for j in range(n+1)]
  for sign in [1,-1]:
    hb=(x+sign*s.I*y)**n
    hu=(sign*s.I*s.Rational(5,4)*x+c*y+z)**n
    cases += [('A%d'%sign,hb,-z*s.diff(hb,x),0,0),('B%d'%sign,hu,-sign*s.I*s.Rational(5,4)*hu,0,0)]
  cases += [('gamma',s.Integer(0),s.Integer(0),1,0),('delta',s.Integer(0),s.Integer(0),0,1)]
  for name,harm,q,gam,delta in cases:
    bv=grad(harm)+delta*s.Matrix([0,-x**(n-1)/s.Integer(n-1),0])
    v=s.Matrix([c*bv[0]+s.diff(q,y),c*bv[1]-s.diff(q,x)+bv[2],bv[1]-c*bv[2]+gam*x**(n-1)])
    e=v+d*bv+delta*(x**(n-2)*A*X+(n-2)*x**(n-3)*p2*ez)
    r=v.dot(f1)+2*D((A*X).dot(bv))+2*(U*X).dot(grad(bv[2]))
    actual=lap(r)+2*D(curl(e)[2])
    w=s.Matrix([-2*c*h,2*k,0])
    predicted=w.dot(grad(lap(q)))+4*D(contract(A,s.hessian(harm,xyz)))+2*h*(n-2)*((n-1)*gam-(1+c*c)*delta)*x**(n-3)+4*contract(H,s.hessian(bv[2],xyz))
    assert s.expand(actual-predicted)==0,(n,name)
  print('n',n,'all',len(cases),'symbol kernel basis columns agree exactly over Q(i), with nine symbolic lower-jet parameters',flush=True)
print('PASS generalized transfer formula',flush=True)
