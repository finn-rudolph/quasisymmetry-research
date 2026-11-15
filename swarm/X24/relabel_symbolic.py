"""Symbolic-n third-generation pressure-relabel calculation, exact Q(n,low jets)."""
import sympy as s
x,y,z=s.symbols('x y z'); n=s.symbols('n',integer=True,positive=True)
a,b,k,h,c,d,cp,pxx,pxy,pyy=s.symbols('a b k h c d cp pxx pxy pyy')
X=s.Matrix([x,y,z]); ex=s.Matrix([1,0,0]); ez=s.Matrix([0,0,1]); u=s.Matrix([0,-1,c]); rho2=1+c*c
A=s.Matrix([[a,b,k],[b-c-d,-a-h,c*h],[k-1,c*h,h]])
P=s.Matrix([[pxx,pxy,-a],[pxy,pyy,-b],[-a,-b,-k]])
f1=2*A.T*ez
u1=c*A*X+cp*x*ez+(P*X).cross(ez)+ex.cross(A*X)-u*(f1.dot(X)); U=u1.jacobian(X)
# All displayed high polynomials have common formal factor x**n.
def dd(g,j):return s.diff(g,(x,y,z)[j])+(n*g/x if j==0 else 0)
def grad(g):return s.Matrix([dd(g,j) for j in range(3)])
def lap(g):return sum(dd(dd(g,j),j) for j in range(3))
def D(g):return -dd(g,1)+c*dd(g,2)
def curl(v):return s.Matrix([dd(v[2],1)-dd(v[1],2),dd(v[0],2)-dd(v[2],0),dd(v[1],0)-dd(v[0],1)])
def simp(g):return s.factor(s.cancel(s.expand(g)))
t=c*y+z
amp=2-2*n*(k-1)-2*n*h*t/x  # a_n / x^n
H=rho2*((2-2*n*(k-1))*x*x/((n+1)*(n+2))-2*h*x*t/(n+1))
bv=s.Matrix([dd(H,2),-c*dd(H,0)/rho2,-dd(H,0)/rho2]); q=-H
assert simp(lap(H)-rho2*amp)==0
assert all(simp(curl(bv)[j]+amp*u[j])==0 for j in range(3))
assert simp(sum(dd(bv[j],j) for j in range(3)))==0
assert simp(D(bv[2]))==0
assert simp(dd(q,2)+bv[0])==0
print('Explicit response solves next top block for symbolic n and lower data',flush=True)
# Ccal of degree-(n+1) pseudofamily residual a*u, ua=0.
Ua=U*u
original=2*(Ua[1]*dd(amp,0)-Ua[0]*dd(amp,1)+(U*ex).dot(grad(amp))+u1.dot(grad(dd(amp,0))))
# Coupling response into one subsequent level.
v=s.Matrix([c*bv[0]+dd(q,1),c*bv[1]-dd(q,0)+bv[2],bv[1]-c*bv[2]])
e=v+d*bv
r=v.dot(f1)+2*D((A*X).dot(bv))+2*u1.dot(grad(bv[2]))
response=lap(r)+2*D(curl(e)[2])
answer=simp(original+response)
print('Total third-generation scalar / x^n:',answer,flush=True)
print('z derivative:',simp(s.diff(answer,z)),flush=True)
assert simp(s.diff(answer,z))==0
print('PASS third-generation obstruction is planar, absorbed by pressure-stream transfer',flush=True)
