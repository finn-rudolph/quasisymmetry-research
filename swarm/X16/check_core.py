"""Short independent exact checks for the parent X16 proofs.

Run only with swarm/sw run X16 swarm/X16/check_core.py.
The long analytic and monodromy arguments are in the proof files.
"""
import sympy as s


def zero(expr, name):
    assert s.simplify(expr) == 0, name
    print(name + ': exact PASS', flush=True)


r, c = s.symbols('r c', real=True, positive=True)
chi = c / r**2


def B(f):
    return s.diff(chi, r) * s.diff(f, r) + (1-c*c) / r**2 * s.diff(chi, c) * s.diff(f, c)


F = s.factor(B(chi))
G = s.factor(B(F))
zero(F-(1+3*c*c)/r**6, 'Kelvin dipole F')
zero(G-6*c*(3+5*c*c)/r**10, 'Kelvin dipole G')
minor = s.diff(F,r)*s.diff(G,c)-s.diff(F,c)*s.diff(G,r)
zero(minor-36*(5*c**4+6*c*c-3)/r**17, 'Kelvin rank-two minor')
assert minor.subs({r:1,c:s.Rational(1,2)}) == -s.Rational(171,4)
assert G.subs({r:1,c:s.Rational(1,2)}) == s.Rational(51,4)

X, C, K = s.symbols('X C K', real=True, positive=True)
p = s.sqrt(X*X-1)
R = X*X
h = X**3/(X*X-1)
a = h*(C-X)
beta = -(R+a)/p
w = K*p/(C-X)


def dp(f):
    return s.diff(f,X)*p/X


zero(dp(a)-((p*p-2)*a-R*R)/(p*R), 'TK0 integrated first-order a equation')
zero(a*dp(w)+beta*w, 'TK0 transverse frame integration')
I = (C*C-1)/(C*C*(C-X))+1/(C*C*X)+2*s.log((C-X)/X)/C**3
zero(s.diff(I,X)-(1-1/X**2)/(C-X)**2, 'TK0 logarithmic primitive')
zero(dp(h)/h - (dp(a)+R/p)/a, 'TK0 homogeneous b multiplier')
zero(h*K*dp(I)-s.diff(a,C)*w/a, 'TK0 inhomogeneous b integration')
d = 2*K*h/C**3
zero(p*d*dp(d)-2*d*d+d*d*(X*X+3)/(X*X), 'TK0 nonzero logarithm-squared coefficient')
print('All parent exact algebra checks passed. No numerical inference used.')
