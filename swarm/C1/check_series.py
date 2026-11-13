"""Independent check of the order-by-order bookkeeping in nae.py: take the truncated solution
X = r0 + r X1 + r^2 X2 + r^3 X3 + r^4 X4 (orders solved in run4.py, twist w(zeta) arbitrary),
compute E, g_{theta zeta}, Jac and the radial force equation EXACTLY as polynomials in r, and list the lowest
order in r at which each equation is violated.  Run after run4.py."""
import os
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
import sympy as sp, pickle
from nae import *
d = pickle.load(open(HERE + "order4_2_1.pkl", "rb"))
X, NUM, subs_all = d["X"], d["NUM"], d["subs_all"]
K1, K2 = sp.symbols("K1 K2", real=True)
kc = {k1: K1, k2: K2}
num = {K1: sp.Rational(1, 3), K2: sp.Rational(1, 5), sp.Symbol("E3c3", real=True): sp.Rational(1, 7),
       sp.Symbol("E3s3", real=True): sp.Rational(-1, 11), sp.Symbol("mu1"): sp.Rational(2, 13),
       sp.Symbol("E4c4", real=True): sp.Rational(1, 17), sp.Symbol("E4s2", real=True): sp.Rational(1, 19),
       sp.Symbol("E4s4", real=True): sp.Rational(-1, 23)}
Nmax = 3
Xfull = sp.zeros(3, 1)
for n in range(1, Nmax + 1):
    Xfull += r**n * X[n].subs(subs_all).subs(num)
Xr, Xt = sp.diff(Xfull, r), sp.diff(Xfull, th)
Xz = (sp.Matrix([0, 0, 1]) + D(Xfull)).subs(kc).doit().subs(num)
dot = lambda a, b: sp.expand((a.T * b)[0])
E = dot(Xt, Xt); gtz = dot(Xt, Xz); grt = dot(Xr, Xt)
jac = sp.expand(sp.Matrix.hstack(Xr, Xt, Xz).det())
mu1 = num[sp.Symbol("mu1")]
Lam0 = sp.Rational(5, 2)
Lam = Lam0 * (1 + mu1 * r**2)
q4 = sp.expand(Lam * (sp.diff(grt, th) - sp.diff(E, r)) + sp.diff(Lam, r) / 2 * E + 2 * r * Lam**2)
def lowest(expr, what):
    P = sp.Poly(sp.expand(expr), r)
    for (m,), c in sorted(P.terms()):
        c = sp.simplify(c)
        if what == "zeta":
            c = sp.simplify(sp.diff(c, ze))
        elif what == "theta":
            c = sp.simplify(sp.diff(c, th))
        if c != 0:
            return m
    return None
print("truncation at X_%d" % Nmax)
print("d_zeta E     first violated at r^", lowest(E, "zeta"), " (expected", Nmax + 2, ")")
print("d_theta gtz  first violated at r^", lowest(gtz, "theta"), " (expected", Nmax + 1, ")")
print("d_theta Jac  first violated at r^", lowest(jac, "theta"), " (expected", Nmax + 1, ")")
print("Q4           first violated at r^", lowest(q4, "none"), " (expected", Nmax + 1, ")")
