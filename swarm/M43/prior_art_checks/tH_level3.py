"""prior M43, test H: next Newton level at O*: sigma^2 constant mu_i and the cubic parts kappa_i(t) of the three
cokernel equations restricted to the B-face tangent plane (t = a k1 + b k2, normal part solved to 2nd order).
Exact at rational p."""
import sys, os, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'm42'))
from m42lib import *
import sympy as sp
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tG_newton.py')).read().split('def run(pt):')[0].split('t0 = time.time()')[1])
a, b = sp.symbols('a b'); t0 = time.time()
pts = {'p0': (Fraction(1), Fraction(-2), Fraction(3, 2)), 'h=s (1,-2,1)': (Fraction(1), Fraction(-2), Fraction(1)), 'random (3,5,7)': (Fraction(3), Fraction(5), Fraction(7))}
def run(pt):
    g = sp.Rational(pt[1].numerator, pt[1].denominator)
    yst = sp.Matrix([-32 / g, 0, 0, 32 / g]); ystar = dict(zip(ys, yst))
    Ls = layers_at(pt)
    L0 = sp.Matrix([l[0] for l in Ls]); L1 = sp.Matrix([l[1] for l in Ls]); L2 = sp.Matrix([l[2] for l in Ls])
    J0 = L0.jacobian(ys).subs(ystar); J1 = L1.jacobian(ys).subs(ystar)
    H0 = [sp.hessian(L0[j], ys).subs(ystar) for j in range(5)]
    C = J0.T.nullspace(); K = J0.nullspace()
    H = lambda u, v: sp.Matrix([(u.T * H0[j] * v)[0] for j in range(5)])
    l1 = L1.subs(ystar); l2 = L2.subs(ystar)
    sol = J0.gauss_jordan_solve(-l1)[0]; n1 = sol.subs({s: 0 for s in sol.free_symbols})
    mu = [sp.simplify((c.T * (l2 + J1 * n1 + H(n1, n1) / 2))[0]) for c in C]
    t = a * K[0] + b * K[1]
    rhs = -H(t, t) / 2
    sol2, tau2 = J0.gauss_jordan_solve(rhs); n2 = sol2.subs({s: 0 for s in tau2})
    y = yst + t + n2
    sub = dict(zip(ys, list(y)))
    kap = []
    for c in C:
        e = sp.expand(sum(ci * L0[j].subs(sub, simultaneous=True) for j, ci in enumerate(c) if ci != 0))
        P = sp.Poly(e, a, b)
        low = {m: v for m, v in P.terms() if sum(m) <= 3}
        kap.append(sp.factor(sum(v * a**m[0] * b**m[1] for m, v in low.items())))
    return mu, kap
for name in ('p0', 'h=s (1,-2,1)', 'random (3,5,7)'):
    mu, kap = run(pts[name])
    print(name, '\n   mu =', mu, '\n   cubic parts =', kap, '  (%.1fs)' % (time.time() - t0), flush=True)
# consistency: cubic parts must vanish on the tangent of C5 at O*:  (a, b) = (24/(g0 s0), 1) in the free coordinates (s2, ni2)
