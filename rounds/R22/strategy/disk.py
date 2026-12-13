"""S6. Rank-one rotational controls and disk curl, exact internal checks.
From root SW_MEM_GB=1 SW_THREADS=1 swarm/sw run S6 rounds/R22/strategy/disk.py
"""
import sympy as sp
t = sp.Symbol("t", positive=True)
z = sp.Symbol("z", real=True)
# t=R^2, analytic near t=1; z may have either sign.
one = sp.Integer(1)
P = (t-1)**2/8 + 3*one/2*((t**2/2+t)*sp.log(t)-5*t**2/4+t+one/4)
f = -3*(t*sp.log(t)-t+1)
cases = [
    ("vertical Hessian", (t-1)**4+(t/2-24*t*(t-1)**2)*z**2
     +(48*t**2-32*t)*z**4-64*t*z**6/5, [0,1]),
    ("radial Hessian", P+f*z**2+z**4, [1,0])
]
def axis(expr):
    return sp.expand(expr.subs({z:0,t:1}))

for name, psi, hess in cases:
    assert sp.simplify(4*t*psi.diff(t,2)+psi.diff(z,2)-t)==0
    assert all(axis(expr)==0 for expr in (psi,psi.diff(t),psi.diff(z),psi.diff(t,z)))
    assert [axis(4*t*psi.diff(t,2)),axis(psi.diff(z,2))]==hess
    F=(1+4*t*psi.diff(t)**2+psi.diff(z)**2)/t
    assert axis(F)==1 and axis(2*sp.sqrt(t)*F.diff(t))==-2
    print(name,"Delta*Psi=R^2, Hessian",hess,"F_R=-2. PASS")

# Frenet components in the order N, L, T. Differentiate at fixed disk point.
x,y,k,k1,s,s1,tau,h,b,g,g1=sp.symbols("x y k k1 s s1 tau h b g g1")
def vel(P):
    return (P.diff(k)*k1+P.diff(s)*s1+P.diff(g)*g1+
            sp.Matrix([[0,-tau,k],[tau,0,0],[-k,0,0]])*P
            -b*y*P.diff(x)+h*x*P.diff(y))
def curlrow(P):
    W=vel(P)
    return sp.expand(W.diff(x).dot(P.diff(y))-W.diff(y).dot(P.diff(x)))
V=sp.Matrix([x/k,k*(s*x+y),0])
base=2*tau+k**2*(s1+h+b*(s**2+k**-4))
assert sp.expand(curlrow(V)-base)==0
for n in range(2,10):
    delta=sp.Matrix([0,g*x**n,0])
    expected=n*k*((g1+(2*b*s-k1/k)*g)*x**(n-1)-(n-1)*b*g*x**(n-2)*y)
    # The pure quadratic term has higher disk degree 2n-2.
    assert sp.expand(curlrow(V+delta)-base-expected-b*n**2*g**2*x**(2*n-2))==0
print("Disk curl, Riccati and terminal variation degrees 2 through 9. PASS")
