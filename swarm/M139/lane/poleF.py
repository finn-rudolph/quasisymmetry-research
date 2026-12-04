"""Theorem F / Proposition F: direct expansion of (E23g), (E32g), (E11g) at a pole m = s^-k (exact check of the algebra).

For ARBITRARY polynomial test functions s(x,y,z), c(x,y,z), F(y,z) (not solutions) and m := s^-k, k = 1, 2, 3, the
hand forms of Section 4.2 (those verified by torusA.py / numcheck.py),
   R23 = (1/2) m D(sig1) - m (p_y - 2v) sig1 - p_y (k_N + sig1) + P1 w + D(P1)
   R32 = 2 Dv - 4 p_y v - (1 + 1/m) a_p + m F (N(P1) - sig2 P1) - m^2 F sig1^2
   R11 = (a_p - 2 p_y w)/m + a_p + 2 p_y v - 2 v^2 + F m (N(P1) + (c_y + 2 k_N) P1) - (1/2) F m^2 sig1^2
with r = (1/2) log m, v = D r, w = d_y r, k_N = N r (computed here from m by the quotient rule, on rational functions),
are compared at random rational points with the rewritten forms used in the proof (a = D s, b = d_y s, e = N s):
   R23 = s^-k ((1/2) D(sig1) - p_y sig1) - k a sig1 s^(-k-1) + (k/2)(p_y e - P1 b)/s - p_y sig1 + D(P1)
   R32 = k a^2/s^2 - k D(a)/s + 2 k p_y a/s - (1 + s^k) a_p + F s^-k (N(P1) - sig2 P1) - F s^(-2k) sig1^2
   R11 = s^k a_p + k p_y b s^(k-1) + a_p - k p_y a/s - (k^2/2) a^2/s^2 + F s^-k (N(P1) + c_y P1) - k F e P1 s^(-k-1)
         - (1/2) F s^(-2k) sig1^2
Second part: for k = 1 the leading coefficients at the pole (s -> 0 along x, exact rational evaluation):
   s^2 R23 -> -a0 sig*,    s^2 R32 -> a0^2 - F sig*^2,    s^2 R11 -> -a0^2/2 - F e0 P* - F sig*^2/2.
Everything is exact (Fractions); rational functions are pairs (numerator, denominator) of polynomials (lp.LP).
"""
import random
from fractions import Fraction as Fr
from lp import *

def V(n): return LP.var((n, ()))
x, y, z = V("x"), V("y"), V("z")
half = Fr(1, 2)

class RF:
    """rational function num/den, num and den polynomials in x, y, z"""
    def __init__(self, num, den=None):
        self.n = num if isinstance(num, LP) else LP.const(num)
        self.d = den if den is not None else LP.const(1)
    def __add__(self, o):
        o = o if isinstance(o, RF) else RF(o)
        return RF(self.n * o.d + o.n * self.d, self.d * o.d)
    __radd__ = __add__
    def __neg__(self): return RF(-self.n, self.d)
    def __sub__(self, o): return self + (-(o if isinstance(o, RF) else RF(o)))
    def __rsub__(self, o): return (-self) + o
    def __mul__(self, o):
        o = o if isinstance(o, RF) else RF(o)
        return RF(self.n * o.n, self.d * o.d)
    __rmul__ = __mul__
    def __truediv__(self, o):
        o = o if isinstance(o, RF) else RF(o)
        return RF(self.n * o.d, self.d * o.n)
    def der(self, op):
        return RF(op(self.n) * self.d - self.n * op(self.d), self.d * self.d)
    def val(self, pt):
        return evalp(self.n, pt) / evalp(self.d, pt)

def evalp(pol, pt):
    tot = Fr(0)
    for mono, cf in pol.d.items():
        t = cf
        for (name, _), e in mono: t = t * pt[name] ** e
        tot += t
    return tot

def dvar(pol, name): return pol.diffvar((name, ()))

def setup(seed):
    random.seed(seed)
    q = lambda: Fr(random.randint(-5, 5), random.randint(2, 9))
    F = 3 + q() * y + q() * z + q() * y * z + Fr(1, 3) * y * y + Fr(1, 5) * z * z          # > 0 near the origin
    xs = q() + q() * y + q() * z + q() * y * z + q() * y * y                               # pole locus x = xs(y,z)
    s = (x - xs) * (1 + q() * x + q() * y * z)
    c = q() + q() * x + q() * y + q() * z + q() * x * y + q() * x * z + q() * y * z + q() * x * x + q() * x * y * z
    return F, xs, s, c

def build(F, s, c, k):
    Dp = lambda f: dvar(f, "y") + F * dvar(f, "x")            # D on polynomials
    Np = lambda f: dvar(f, "z") + c * dvar(f, "y")            # N on polynomials
    Yp = lambda f: dvar(f, "y")
    D = lambda g: g.der(Dp); N = lambda g: g.der(Np); Y = lambda g: g.der(Yp)
    Fr_, cr, sr = RF(F), RF(c), RF(s)
    py = RF(dvar(F, "y"), 2 * F); pz = RF(dvar(F, "z"), 2 * F)
    ap = Y(py) - 2 * py * py
    P1 = pz + cr * py
    sig1 = D(cr) + 2 * P1; sig2 = Y(cr) + 2 * P1
    m = RF(LP.const(1), s ** k)
    # r = (1/2) log m:  derivative of r along a derivation = (derivative of m)/(2m)
    v = D(m) / (2 * m); w = Y(m) / (2 * m); kN = N(m) / (2 * m)
    R23 = half * m * D(sig1) - m * (py - 2 * v) * sig1 - py * (kN + sig1) + P1 * w + D(P1)
    R32 = 2 * D(v) - 4 * py * v - (1 + 1 / m) * ap + m * Fr_ * (N(P1) - sig2 * P1) - m * m * Fr_ * sig1 * sig1
    R11 = (ap - 2 * py * w) / m + ap + 2 * py * v - 2 * v * v + Fr_ * m * (N(P1) + (Y(cr) + 2 * kN) * P1) - half * Fr_ * m * m * sig1 * sig1
    a, b, e = D(sr), Y(sr), N(sr)
    si = 1 / sr
    S23 = si ** k * (half * D(sig1) - py * sig1) - k * a * sig1 * si ** (k + 1) + Fr(k, 2) * (py * e - P1 * b) * si - py * sig1 + D(P1)
    S32 = k * a * a * si ** 2 - k * D(a) * si + 2 * k * py * a * si - (1 + sr ** k) * ap + Fr_ * si ** k * (N(P1) - sig2 * P1) - Fr_ * si ** (2 * k) * sig1 * sig1
    S11 = sr ** k * ap + k * py * b * sr ** (k - 1) + ap - k * py * a * si - Fr(k * k, 2) * a * a * si ** 2 \
          + Fr_ * si ** k * (N(P1) + Y(cr) * P1) - k * Fr_ * e * P1 * si ** (k + 1) - half * Fr_ * si ** (2 * k) * sig1 * sig1
    return dict(R23=R23, R32=R32, R11=R11, S23=S23, S32=S32, S11=S11, a=a, b=b, e=e, sig1=sig1, P1=P1, F=Fr_)

ok = True
for k in (1, 2, 3):
    for seed in (1, 2):
        F, xs, s, c = setup(seed)
        Q = build(F, s, c, k)
        random.seed(100 + seed)
        for _ in range(3):
            pt = {"x": Fr(random.randint(-9, 9), 13), "y": Fr(random.randint(-9, 9), 17), "z": Fr(random.randint(-9, 9), 19)}
            good = all(Q["R" + t].val(pt) == Q["S" + t].val(pt) for t in ("23", "32", "11")) and Q["R23"].val(pt) != 0
            ok &= good
    print("k = %d: rewritten forms of (E23g), (E32g), (E11g) for m = s^-k agree exactly with the hand forms at 6 rational points: %s" % (k, ok))
assert ok

# leading coefficients at a simple pole
F, xs, s, c = setup(3)
Q = build(F, s, c, 1)
y0, z0 = Fr(1, 7), Fr(-2, 11)
x0 = evalp(xs, {"x": Fr(0), "y": y0, "z": z0})
p0 = {"x": x0, "y": y0, "z": z0}
a0, e0, sg, Ps, F0 = (Q[t].val(p0) for t in ("a", "e", "sig1", "P1", "F"))
lead = {"R23": -a0 * sg, "R32": a0 * a0 - F0 * sg * sg, "R11": -a0 * a0 / 2 - F0 * e0 * Ps - F0 * sg * sg / 2}
okl = True
for nme in ("R23", "R32", "R11"):
    errs = []
    for eps in (Fr(1, 10**5), Fr(1, 10**10)):
        pt = {"x": x0 + eps, "y": y0, "z": z0}
        sv = evalp(s, pt)
        errs.append(float(Q[nme].val(pt) * sv * sv / lead[nme] - 1))
    print("k = 1: s^2 %s / (leading coefficient) - 1 at distance 1e-5, 1e-10 from the pole: %.2e  %.2e" % (nme, errs[0], errs[1]))
    okl &= abs(errs[1]) < 1e-6 and abs(errs[1]) < abs(errs[0]) / 100
assert okl
print("direct expansion at the pole: rewritten forms and simple-pole leading coefficients confirmed (exact arithmetic)")
