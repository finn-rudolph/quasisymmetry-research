"""Referee: the lane's two exact type 4/3 controls, recomputed with the referee's own rows (rows_check.py, written
from the Lean definitions), and one negative control for 19π.

1. 26C's witness (statements/ThirdSpeedExclusion.md): A = sqrt(101/89), om = sqrt(27/(4A)), n = 4 om/3,
   I2 = A om/3, U = V = 1, the listed strength coefficients, j2 = 0. Claim: Q2 = C32 = Q3 = 0 (P4).
2. 25C's and 25F's second witness (statements/CubicPairConic.md): the same with U = 0, V = 4 om^3/243 and
   B04 = -3864195/2611456. Claim: P4 and C43 = 0 with the (3,3) pair active, and C42 not 0.
3. 19π with B03 not 0: the identity with the fixed polynomials is expected to fail (NL1a: B03 = 0 matters).

The scalars are exact elements of Q(t), t = om, t^4 = 64881/1616 (so A = 27/(4 t^2), A^2 = 101/89).

Run from the root:  swarm/sw run X325 swarm/X325/review/mech/rows_check_43.py
"""
import sys
from pathlib import Path

from flint import fmpq

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rows_check  # noqa: E402
from rows_check import Ctx, Data, Q, ZERO  # noqa: E402

CC = Q(64881, 1616)


class Alg:
    """An element c0 + c1 t + c2 t^2 + c3 t^3 of Q(t), t^4 = CC."""
    __slots__ = ("c",)

    def __init__(self, c):
        self.c = tuple(c)

    @staticmethod
    def of(x):
        return x if isinstance(x, Alg) else Alg((fmpq(x), ZERO, ZERO, ZERO))

    def __add__(self, o):
        return Alg(a + b for a, b in zip(self.c, Alg.of(o).c))

    __radd__ = __add__

    def __neg__(self):
        return Alg(-a for a in self.c)

    def __sub__(self, o):
        return self + (-Alg.of(o))

    def __rsub__(self, o):
        return Alg.of(o) - self

    def __mul__(self, o):
        o = Alg.of(o)
        out = [ZERO] * 8
        for i, a in enumerate(self.c):
            if a != 0:
                for j, b in enumerate(o.c):
                    out[i + j] += a * b
        return Alg(out[i] + CC * out[i + 4] for i in range(4))

    __rmul__ = __mul__

    def inv(self):
        c0, c1, c2, c3 = self.c                      # x = u + t v, u = c0 + c2 s, v = c1 + c3 s, s = t^2
        conj = Alg((c0, -c1, c2, -c3))
        y = self * conj                              # in Q(s): y0 + y1 s
        assert y.c[1] == 0 and y.c[3] == 0
        y0, y1 = y.c[0], y.c[2]
        norm = y0 * y0 - CC * y1 * y1                # s^2 = CC
        assert norm != 0
        return conj * Alg((y0 / norm, ZERO, -y1 / norm, ZERO))

    def __truediv__(self, o):
        return self * Alg.of(o).inv()

    def __rtruediv__(self, o):
        return Alg.of(o) * self.inv()

    def __pow__(self, n):
        out = Alg.of(1)
        for _ in range(n):
            out = out * self
        return out

    def __eq__(self, o):
        return self.c == Alg.of(o).c

    def __ne__(self, o):
        return not self == o

    def __hash__(self):
        return hash(self.c)

    def __repr__(self):
        return " + ".join("%s t^%d" % (a, i) for i, a in enumerate(self.c) if a != 0) or "0"

    def approx(self):
        t = float(CC.p) / float(CC.q)
        t = t ** 0.25
        return sum(float(a.p) / float(a.q) * t ** i for i, a in enumerate(self.c))


class CtxAlg(Ctx):
    def const(self, c):
        c = Alg.of(c)
        return {(0, 0): c} if c != 0 else {}

    def scale(self, c, x):
        c = Alg.of(c)
        return self.clean({m: c * v for m, v in x.items()})


class Third(Data):
    """The type 4/3 conic of 26C's witness with the wave (U + iV) Z^2 at (3,3)."""

    def __init__(self, U, V, b04):
        t = Alg((ZERO, fmpq(1), ZERO, ZERO))
        self.a = a = Q(4, 3)
        self.om = om = t
        self.A = A = Q(27, 4) * (t * t).inv()
        assert A * A == Q(101, 89) and om * om * A == Q(27, 4)
        self.n = a * om
        R = self.R = CtxAlg(A, om)
        self.I2 = A * om / 3
        self.I4 = Q(231, 404) * self.I2
        self.pp, self.pp2 = Q(-444, 101), ZERO
        self.j2 = self.j4 = self.I6 = self.pp4 = ZERO
        self.b = {(m - j, j): ZERO for m in range(2, 6) for j in range(m + 1)}
        self.b[(0, 2)] = Q(989, 404)
        self.b[(2, 0)] = Q(545, 202)
        self.b[(1, 2)] = Q(-529, 6464)
        self.b[(3, 0)] = Q(-125, 6464)
        self.b[(0, 4)] = b04
        self.U, self.V = U, V
        self.k, self.kinv = R.kpow(1), R.kpow(-1)
        self.sigma = R.scale(1 / om, {(-1, 1): fmpq(1)})
        self.tau = R.add(R.const(self.I2 + (1 - a) * A * om), R.scale(-om, R.kpow(-2)))
        xi = R.sub(R.kpow(2), R.const(A))
        eta = R.scale(-1 / om, {(1, 1): fmpq(1)})
        self.xi, self.eta = xi, eta
        Z = [(R.const(1), {})]
        for _ in range(2):
            x, y = Z[-1]
            Z.append((R.sub(R.mul(x, xi), R.mul(y, eta)), R.add(R.mul(x, eta), R.mul(y, xi))))
        self.Z = Z
        zero = ({}, {})
        self.modes = {s: zero for s in [(1, 1), (2, 2), (3, 1), (3, 3), (4, 2), (4, 4)]}
        self.modes[(3, 3)] = self.pair((U, V), Z[2])
        self.build_sources()


def rows_through_four(d):
    R = d.R
    for (j, m), (x, y) in d.modes.items():
        assert R.add(R.D(x), R.scale(m * d.n, y)) == {} and R.sub(R.D(y), R.scale(m * d.n, x)) == {}, (j, m)
    # Gc = pD^2 + Yc^2 with pD = Dk/k - n sigma, Yc = tau - I2 + n/K: expected (A^2 - 1)(n - om)^2
    pD = R.sub({(-1, 1): fmpq(1)}, R.scale(d.n, d.sigma))
    Yc = R.add(R.sub(d.tau, R.const(d.I2)), R.scale(d.n, R.kpow(-2)))
    Gc = R.add(R.mul(pD, pD), R.mul(Yc, Yc))
    assert R.sub(Gc, R.const((d.A * d.A - 1) * (d.n - d.om) ** 2)) == {}
    rows_check.DMAX = 4
    S = d.shapes(4)
    assert d.column(S[1], 1, 0) == {}, "Riccati"
    rows = {}
    for m in range(2, 5):
        T = d.terminal(S[m], m)
        assert T.coeff(m - 2, 1) == {}, "pivot row C_%d1" % m
        for i in range(m):
            rows[(m, i)] = T.coeff(m - 1 - i, i)
    return rows


def report(name, rows):
    out = {}
    for key, label in [((2, 0), "Q2/n"), ((3, 2), "C32"), ((3, 0), "Q3/(2n)"), ((4, 2), "C42"), ((4, 3), "C43"),
                       ((4, 0), "Q4/(3n)")]:
        out[label] = rows[key] == {}
        print("    %-8s %s" % (label, "= 0" if out[label] else "not 0 (%d terms)" % len(rows[key])))
    return out


def main():
    good = True
    print("26C witness: type 4/3, U = V = 1, B04 = 0", flush=True)
    z = report("26C", rows_through_four(Third(Q(1), Q(1), ZERO)))
    ok = z["Q2/n"] and z["C32"] and z["Q3/(2n)"] and not (z["C42"] and z["C43"] and z["Q4/(3n)"])
    print("    P4 holds and P5 fails: %s" % ok, flush=True)
    good &= ok

    print("25C/25F witness: type 4/3, U = 0, V = 4 om^3/243, B04 = -3864195/2611456", flush=True)
    t = Alg((ZERO, fmpq(1), ZERO, ZERO))
    d = Third(ZERO, 4 * t ** 3 / 243, Q(-3864195, 2611456))
    rows = rows_through_four(d)
    z = report("25F", rows)
    ok = z["Q2/n"] and z["C32"] and z["Q3/(2n)"] and z["C43"] and not z["C42"]
    c = rows[(4, 2)].get((0, 0), ZERO)
    print("    constant even coefficient of C42: %r  (about %.12g)" % (c, Alg.of(c).approx()))
    lane = Q(-7147047 * 808, 81 * 36315560) * t ** 3     # -7147047 101^(1/4) sqrt(3) 89^(3/4) / 36315560
    print("    the lane's logged value in the same field: %r  (about %.12g); equal: %s"
          % (lane, lane.approx(), Alg.of(c) == lane))
    print("    P4 and C43 = 0 with (3,3) active, C42 not 0: %s" % ok, flush=True)
    good &= ok

    print("19π with B03 = 3/7 instead of 0 (the fixed polynomials do not contain B03):", flush=True)
    rows_check.DMAX = 5

    class WithB03(Data):
        def build_sources(self):
            self.b[(0, 3)] = Q(3, 7)
            super().build_sources()

    keep, rows_check.Data = rows_check.Data, WithB03
    try:
        same1 = rows_check.run(1, 1)[0]
        same2 = rows_check.run(2, 1)[0]
    finally:
        rows_check.Data = keep
    print("    identity still holds with B03 not 0: type 1 %s, type 2 %s" % (same1, same2))
    print("REFEREE CONTROLS AS EXPECTED" if good else "A CONTROL FAILED")
    sys.exit(0 if good else 1)


if __name__ == "__main__":
    main()
