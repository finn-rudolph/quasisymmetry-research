"""Referee check of closed_flow.txt (the reversible resonant helix) with the referee engine."""
import sympy as sp
from fractions import Fraction as R
from engine import Hierarchy, CQ
from linalg_util import aug_jacobian, stationary

H = Hierarchy()
EVEN, ODD = [0, 3, 4, 7, 8], [1, 2, 5, 6]
x0 = [CQ(1), CQ(0), CQ(0), CQ(R(1, 4)), CQ(R(-1, 2)), CQ(0), CQ(0)]
w = CQ(R(3, 2))
z, ell = sp.symbols("z ell")

def BA_at(lgg):
    consts = dict(hF=CQ(R(-3, 4)), hFF=CQ(0), hFFF=CQ(0), omF=CQ(0), omG=CQ(0), lFF=CQ(0), lFG=CQ(0), lGG=CQ(lgg))
    consts = stationary(H, x0, w, consts, ["hFF", "lFF"])
    f0, xi0, Jf, Jxi, tau0, dtau = aug_jacobian(H, x0, w, consts, ["hFF", "lFF"])
    aug = Jf.col_join(sp.zeros(2, 9))
    assert aug.extract(EVEN, EVEN) == sp.zeros(5) and aug.extract(ODD, ODD) == sp.zeros(4)
    A, B = aug.extract(EVEN, ODD), aug.extract(ODD, EVEN)
    return consts, A, B, xi0, Jxi, tau0, dtau

c0, A0, B0, *_ = BA_at(R(0))
c1, A1, B1, *_ = BA_at(R(1))
assert A0 == A1
Bl = B0 + ell * (B1 - B0)
cp = sp.factor((Bl * A0).charpoly(z).as_expr())
print("charpoly(BA) in ell (linear interpolation, exact since B is affine in ell: checked at ell=2 below):", cp)
c2, A2, B2, *_ = BA_at(R(2))
assert B2 == Bl.subs(ell, 2)
print("hFF, lFF at ell=0:", c0["hFF"], c0["lFF"], " at ell=1:", c1["hFF"], c1["lFF"])
lstar = R(-119693, 11808)
cs, A, B, xi0, Jxi, tau0, dtau = BA_at(lstar)
print("constants at ell*:", {k: v for k, v in cs.items()})
cps = sp.factor((B * A).charpoly(z).as_expr())
print("charpoly at ell*:", cps)
print("d/d ell det(-2 I - BA):", sp.diff(cp, ell).subs({z: -2}), " det B on E:", B[:, 1:].det())
mode, = (A * B + 2 * sp.eye(5)).nullspace()
mode = mode / mode[2]
print("even cosine mode (normalised m-component 1):", list(mode))
w_ = sp.Rational(3, 2)
dk, dd = mode[0], mode[1]
dtau_ = -2 * w_ * dk - 2 * dd
print("k dtau - tau dk:", dtau_ - dk, " via engine tau gradient:", (dtau[:, EVEN] * mode)[0] - dk)
print("Xi4 at the helix:", xi0, " Xi4 cosine amplitude:", (Jxi[:, EVEN] * mode)[0], " dXi/dJ:", Jxi[0, 6])
