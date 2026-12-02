"""Referee check of projection_rank.txt with the referee engine (no r4_exact.json)."""
import sympy as sp
from fractions import Fraction as R
from engine import Hierarchy, CQ
from linalg_util import jacobian

H = Hierarchy()
consts = dict(hF=CQ(R(-4,5)), hFF=CQ(R(-616,125)), hFFF=CQ(0), omF=CQ(R(3,10)), omG=CQ(R(-1,5)),
              lFF=CQ(R(-11241,700)), lFG=CQ(R(2,5)), lGG=CQ(R(1,2)))
x0 = [CQ(1),CQ(R(1,5)),CQ(R(1,10)),CQ(R(1,5)),CQ(R(-2,5)),CQ(R(1,5)),CQ(0)]
w = CQ(R(7,5)); hF = sp.Rational(-4,5); ws = sp.Rational(7,5)
def A_fn(f, Xi, ex):
    # A = (|g|^2 - hF |K|^2)/(2w) with K = k real, g = k a: k^2 (p^2 + w^2/k^4) ... computed from jets
    return None
L, dxi, f0, xi0, _ = jacobian(H, x0, w, consts)
assert all(v == 0 for v in f0), f0
print("Xi4 at the control:", xi0)
# dA and dtau by hand from the coordinates: A = k^2 (p^2 + w^2/k^4 - hF)/(2w), tau = w/k^2 - 2d
k, p, c, d, m, n, J = sp.symbols("k p c d m n J")
X = sp.Matrix([k, p, c, d, m, n, J]); at = dict(zip(X, [1, sp.Rational(1,5), sp.Rational(1,10), sp.Rational(1,5), -sp.Rational(2,5), sp.Rational(1,5), 0]))
A = k**2*(p**2 + ws**2/k**4 - hF)/(2*ws); tau = ws/k**2 - 2*d
dA = sp.Matrix([A]).jacobian(X).subs(at); dtau = sp.Matrix([tau]).jacobian(X).subs(at); dk = sp.Matrix([k]).jacobian(X).subs(at)
assert A.subs(at) == 1 and tau.subs(at) == 1
dR = (dA*L**2 + 2*dA + dk - dtau)*L
print("dR:", list(dR))
rows = sp.Matrix.vstack(*(dxi*L**j for j in range(1, 8)))
for lab, M in [("N1..N6,R", rows[:6,:].col_join(dR)), ("N1..N7", rows),
               ("Xi,N1..N5,R", dxi.col_join(rows[:5,:]).col_join(dR)), ("Xi,N1..N6", dxi.col_join(rows[:6,:]))]:
    print("det(%s) = %s" % (lab, M.det()))
