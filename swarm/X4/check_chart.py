"""Exact rational substitution of the explicit inverse map into L5's e-chart equations."""
import sympy as s

P,v,R=s.symbols('P v R',nonzero=True)
A,a,k=s.symbols('A a k',nonzero=True)
r=(1+v*v)/(R-a*k*v)
phi=v/(a*r)-k*s.log(r)
z=(P/A**2+s.log(r)+v*v/2)/a

def red(f): return s.factor(s.cancel(f))
def dp(f): return s.diff(f,P)
def dq(f): return red(s.diff(f,v)/(2*A*A*v)-a*a*s.diff(f,R)/(2*A*A*R))
def de(f): return red(s.diff(f,R)/(2*A**4*R))
ds=[dp,dq,de]
X=[s.Matrix([red(d(r)),red(r*d(phi)),red(d(z))]) for d in ds]
Delta=red(s.det(s.Matrix.hstack(*X)))
beta=2*A**3*a*v
C=A*A*a*k
mu=red(1/(beta*Delta))
nu=red(beta*(C*Delta-X[1].dot(X[2]))/X[2].dot(X[2]))
B=s.simplify(beta*X[1]+nu*X[2])
assert all(red(w)==0 for w in B-s.Matrix([0,A,A*v]))
Ai=[red(B.dot(x)) for x in X]
checks={
    'R1': B.dot(B)-A*A*(1+v*v),
    'R2': X[1].cross(X[2]).dot(X[1].cross(X[2]))/Delta**2-A**4*(R*R+a*a*(1+v*v)),
    'R3pq': dp(Ai[1])-dq(Ai[0])+1/beta,
    'R3pe': dp(Ai[2])-de(Ai[0]),
    'R3qe': dq(Ai[2])-de(Ai[1]),
    'mu': mu-2*A**5*a*R*(1+v*v)/r**2,
}
for name,f in checks.items():
    assert red(f)==0,(name,red(f))
    print(name,'identically zero',flush=True)
base={A:1,a:1,k:1,v:s.Rational(-3,4),R:s.Rational(13,16)}
print('forward chart determinant at base =',red(1/Delta).subs(base))
print('u(E) at base =',mu.subs(base))
