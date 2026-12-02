"""Tie the referee engine to the lane's second_harmonic.py at the lane's reduction (p = 65521, u = 10177, g = 56767):
over GF(p) (i = sqrt(-1), sigma = sqrt(2) chosen as in the lane), the reduced field's linearization L at the lane's
reduced constants has eigenvalue i sigma, dXi4 . v = 0 for its eigenvector (v_k = 1), and the e^{2 i sigma s}
coefficient of e03 = (k^3/6)(Xi4 - hFFF) on the complex solution v y + u2 y^2 is compared with the lane's 783."""
import sympy as sp
from engine import Hierarchy, Jet, numeric_hierarchy, reduced_field

P = 65521


class Fp:
    __slots__ = ("v",)

    def __init__(self, v):
        self.v = v % P

    def _c(self, o):
        return o if isinstance(o, Fp) else Fp(o)

    def __add__(self, o): return Fp(self.v + self._c(o).v)
    __radd__ = __add__
    def __sub__(self, o): return Fp(self.v - self._c(o).v)
    def __rsub__(self, o): return Fp(self._c(o).v - self.v)
    def __neg__(self): return Fp(-self.v)
    def __mul__(self, o): return Fp(self.v * self._c(o).v)
    __rmul__ = __mul__
    def __truediv__(self, o): return Fp(self.v * pow(self._c(o).v, -1, P))
    def __rtruediv__(self, o): return self._c(o) / self
    def __pow__(self, e): return Fp(pow(self.v, e, P))
    def __repr__(self): return str(self.v)


I = Fp(int(sp.sqrt_mod(-1, P)))
SIG = Fp(int(sp.sqrt_mod(2, P)))
LAM = I * SIG
conv = lambda c: Fp(c.re.numerator * pow(c.re.denominator, -1, P)) + I * Fp(c.im.numerator * pow(c.im.denominator, -1, P))
H = numeric_hierarchy(Hierarchy(), conv)
inv = lambda a, b: Fp(a) / Fp(b)
x0 = [Fp(1), inv(1, 16), inv(1, 32), inv(1, 4), inv(-1, 2), inv(1, 16), Fp(0)]
W = inv(3, 2)
consts = dict(hF=Fp(44789), hFF=Fp(11959), hFFF=Fp(0), omF=Fp(10177), omG=Fp(56767), lFF=Fp(27331), lFG=Fp(1724),
              lGG=Fp(63069))
assert consts["hF"].v == inv(-191, 256).v
f0, Xi0, _ = reduced_field(H, x0, W, consts, Fp(1), I)
print("field at the helix:", f0, " Xi4 at the helix:", Xi0, "(lane hFFF 23961)")


def along(v, order):
    one = Jet([Fp(1)] + [Fp(0)] * order)
    xs = [Jet([a, b] + [Fp(0)] * (order - 1)) for a, b in zip(x0, v)]
    cs = {n: one * c for n, c in consts.items()}
    return reduced_field(H, xs, one * W, cs, one, one * I)


cols, dxi = [], []
for i in range(7):
    e = [Fp(1) if j == i else Fp(0) for j in range(7)]
    f, Xi, _ = along(e, 1)
    cols.append([fj.c[1].v for fj in f]); dxi.append(Xi.c[1].v)
L = sp.Matrix(cols).T
M = (sp.eye(7) * LAM.v - L).applyfunc(lambda z: z % P)
from sympy.polys.matrices import DomainMatrix
from sympy.polys.domains import GF
dM = DomainMatrix.from_Matrix(M).convert_to(GF(P))
print("det(i sigma - L) mod p:", dM.det(), " rank:", dM.rank())
# eigenvector with v_k = 1: solve rows 1..6
A = M[1:, 1:]; b = -M[1:, 0]
y = DomainMatrix.from_Matrix(A).convert_to(GF(P)).inv().to_Matrix() * b
v = [Fp(1)] + [Fp(int(z)) for z in y]
res = [(sum((Fp(int(M[r, c])) * v[c] for c in range(7)), Fp(0))) for r in range(7)]
print("eigen-residual:", res)
print("dXi4 . v mod p:", sum((Fp(dxi[i]) * v[i] for i in range(7)), Fp(0)))
f2, Xi2, _ = along(v, 2)
E2X = sp.Matrix([fj.c[2].v for fj in f2]); E2Xi = Xi2.c[2]
M2 = (sp.eye(7) * (2 * LAM).v - L).applyfunc(lambda z: z % P)
u2 = DomainMatrix.from_Matrix(M2).convert_to(GF(P)).inv().to_Matrix() * E2X
Xi_2 = sum((Fp(dxi[i]) * Fp(int(u2[i])) for i in range(7)), Fp(0)) + E2Xi
print("y^2 coefficient of Xi4:", Xi_2, " of e03 = Xi4_2/6:", Xi_2 / 6, " (lane: e03 -> 783, e12 -> 2349 = 3*783)")
