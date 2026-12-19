"""Audit the local second-order extension in local.md. Identities in jets over Q(sqrt(3))."""
import sympy as sp

x,y,z=sp.symbols('x y z',real=True)
s=sp.Function('s')(x,y)
k=sp.sqrt(3)
c=sp.cos(2*k*z)
V=sp.Matrix
def grad(f):
    return V([f.diff(t) for t in (x,y,z)])
def div(b):
    return sum(b[i].diff(t) for i,t in enumerate((x,y,z)))
def curl(b):
    return V([b[2].diff(y)-b[1].diff(z),b[0].diff(z)-b[2].diff(x),b[1].diff(x)-b[0].diff(y)])
def perp(b):
    return V([b[0],b[1],0])
def check(title,f):
    # Reject any expression not identically zero after removing s_yy and its derivatives.
    if isinstance(f,sp.MatrixBase):
        for v in f: check(None,v)
    else:
        f=sp.expand_trig(f).expand()
        for j in range(5):
            repl={}
            for t in f.atoms(sp.Derivative):
                if t.expr==s and t.variables.count(y)>=2:
                    repl[t]=sp.diff(s-s.diff(x,2),x,t.variables.count(x),y,t.variables.count(y)-2)
            if not repl: break
            f=f.xreplace(repl).expand()
        a=sp.cancel(f)
        # use cos(k z)^2=1-sin(k z)^2 after expansion
        a=sp.expand(a).subs(sp.cos(k*z)**2,1-sp.sin(k*z)**2)
        assert sp.cancel(a)==0,sp.cancel(a)
    if title: print(title,'ok')

q=grad(s).dot(grad(s))
e=V([0,0,1])
w=k*s*grad(s)*sp.sin(k*z)+e*(s*s+q)*sp.cos(k*z)
j=curl(w)
S=j.cross(w)
Q=j.dot(w)
p=-s*q*sp.cos(k*z)
check('first divergence',div(w))
check('first force',curl(s*e).cross(w)+j.cross(s*e)-grad(p))
check('first pairing',curl(s*e).dot(w)+j.dot(s*e))
check('horizontal',perp(S)-(s*s+q)*(s*grad(s)-grad(q))*(1+c)/2)
check('vertical',S[2]+k*s*(s*q-grad(s).dot(grad(q)))*sp.sin(2*k*z)/2)
check('current',Q-k*s*grad(s).cross(grad(q))[2]*sp.sin(2*k*z)/2)
T=(s*s*q-q*q+c*(7*s*s*q-q*q))/4
D=(perp(grad(T))-perp(S))/s**2
check('transport',s**2*curl(D)[2]+Q.diff(z))
check('horizontal derivative',D-(-s*grad(s)/2+3*grad(q)/4)*(1+c)-c*(3*q/s*grad(s)+3*grad(q)/2))
check('closure',T.diff(z,2)+s*s*div(D)-S[2].diff(z)
      -s*s*((3+9*c)*div(grad(q))-(2+62*c)*q-2*s*s*(1+c))/4)
# Scalar comparison after separation of s and q
r,A,H=sp.symbols('r A H')
L=lambda f: f.diff(r,2)-2*f.diff(r)/r
R=lambda f: r*f.diff(r)
a=-3*r**4/4
b=3*a+sp.Rational(7,2)*r**4
assert sp.solve(L(a)+r**2*(3*A-2)/4,A)==[sp.Rational(14,3)]
assert sp.solve(R(a)+r**2*(3*H-2*r**2)/4,H)==[14*r**2/3]
assert sp.solve(L(b)+r**2*(9*A-62)/4,A)==[sp.Rational(14,3)]
assert sp.solve(R(b)-12*b+r**2*(9*H-2*r**2)/4,H)==[14*r**2/3]
print('scalar elimination ok')
# Complex directional differentiation, bar as independent symbol.
P,N,T,V,U,W=sp.symbols('P N T V U W')
a,F,Fp,Fpp=sp.symbols('a F Fp Fpp')
K=(T*N**2+V*P**2)/2
d=lambda f: sum(f.diff(t)*v for t,v in [(r,P),(P,T),(N,r),(T,U),(V,N),(W,V),(F,Fp*P),(Fp,Fpp*P)])
J=T*V
g=a*P*N+F
h=a*r+Fp
assert sp.expand(d(J-g)-(U*V-(a-1)*T*N-h*P))==0
assert sp.expand(d(T*W+P*V)-(U*W+2*J+P*N))==0
assert sp.expand(d(a*(V*P+r*N)+Fp*N)-(a*(J+2*P*N+r*r)+Fpp*P*N+r*Fp))==0
assert sp.expand(2*J*d(K).subs(U,((a-1)*T*N+h*P)/V)
    -((2*(a-1)*K+h*P*N+2*r*J)*T*N+((2-a)*P*N+2*J)*J*P))==0
print('complex differentiation ok')
