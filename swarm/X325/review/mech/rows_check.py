"""Referee's own evaluation of 19's fifth rows on a conic, written from the blind packet's Lean definitions only
(QS/Defs/DiskPolynomial, PressureSources, PressureShape, PressureRows, PressureConic, PressureFifthSlots).
It uses no lane code: no X313, X324 or X325 reconstruction.

The coefficient ring is Q[k, 1/k, w] / (w^2 = om^2 (2A - k^2 - k^-2)), with D k = w, D w = om^2 (k^-3 - k): the
differential ring of a conic of type a at rational A, om. Everything else is a rational number chosen at random.

For a = 1, 2 it prints: the unit tests (transport of every pair, row 1 = Riccati = 0, the pivot rows C_m1 = 0),
the K-ranges of Q5, C52, C53, whether K^10 F = p(K) + eta q(K) holds, and the three numbers H, L, B of
QS.Pressure.FifthSlots against QS.Pressure.FifthValues read from the Lean file.

Run from the root:  swarm/sw run X325 swarm/X325/review/mech/rows_check.py [seed ...]
"""
import random
import re
import sys
from pathlib import Path

from flint import fmpq

ROOT = Path(__file__).resolve().parents[4]
LEAN = ROOT / "lean-pressure/QS/Defs/ConicFifthValues.lean"
DMAX = 5          # rows of order 5 read the curl at degree 4, so P at degree 5 and X at degree 5
ZERO = fmpq(0)


def Q(a, b=1):
    return fmpq(a, b)


class Ctx:
    """The differential ring. An element is a dict {(e, s): c} for c k^e w^s, s in {0, 1}."""

    def __init__(self, A, om):
        self.A, self.om, self.om2 = A, om, om * om

    @staticmethod
    def clean(x):
        return {m: c for m, c in x.items() if c != 0}

    def const(self, c):
        c = fmpq(c)
        return {(0, 0): c} if c != 0 else {}

    def kpow(self, e):
        return {(e, 0): fmpq(1)}

    def add(self, x, y):
        out = dict(x)
        for m, c in y.items():
            out[m] = out.get(m, ZERO) + c
        return self.clean(out)

    def neg(self, x):
        return {m: -c for m, c in x.items()}

    def sub(self, x, y):
        return self.add(x, self.neg(y))

    def scale(self, c, x):
        c = fmpq(c)
        return self.clean({m: c * v for m, v in x.items()})

    def mul(self, x, y):
        if not x or not y:
            return {}
        out = {}
        A2, om2 = 2 * self.A, self.om2
        for (e1, s1), c1 in x.items():
            for (e2, s2), c2 in y.items():
                c, e = c1 * c2, e1 + e2
                if s1 + s2 < 2:
                    m = (e, s1 + s2)
                    out[m] = out.get(m, ZERO) + c
                else:                      # w^2 = om^2 (2A - k^2 - k^-2)
                    c = c * om2
                    out[(e, 0)] = out.get((e, 0), ZERO) + A2 * c
                    out[(e + 2, 0)] = out.get((e + 2, 0), ZERO) - c
                    out[(e - 2, 0)] = out.get((e - 2, 0), ZERO) - c
        return self.clean(out)

    def D(self, x):
        out = {}
        A2, om2 = 2 * self.A, self.om2

        def put(m, c):
            out[m] = out.get(m, ZERO) + c
        for (e, s), c in x.items():
            if s == 0:
                if e:
                    put((e - 1, 1), c * e)
            else:                          # D(k^e w) = e k^(e-1) w^2 + k^e om^2 (k^-3 - k)
                if e:
                    put((e - 1, 0), c * e * om2 * A2)
                    put((e + 1, 0), -c * e * om2)
                    put((e - 3, 0), -c * e * om2)
                put((e - 3, 0), c * om2)
                put((e + 1, 0), -c * om2)
        return self.clean(out)


class P:
    """QS.Pressure.Poly: polynomials in u, v over the ring, truncated at total degree DMAX."""

    def __init__(self, R, d=None):
        self.R = R
        self.d = {m: c for m, c in (d or {}).items() if c}

    def new(self, d):
        return P(self.R, d)

    def __add__(self, o):
        out = dict(self.d)
        for m, c in o.d.items():
            out[m] = self.R.add(out.get(m, {}), c)
        return self.new(out)

    def __neg__(self):
        return self.new({m: self.R.neg(c) for m, c in self.d.items()})

    def __sub__(self, o):
        return self + (-o)

    def __mul__(self, o):
        out = {}
        R = self.R
        for (i1, j1), c1 in self.d.items():
            for (i2, j2), c2 in o.d.items():
                if i1 + j1 + i2 + j2 > DMAX:
                    continue
                m = (i1 + i2, j1 + j2)
                out[m] = R.add(out.get(m, {}), R.mul(c1, c2))
        return self.new(out)

    def __pow__(self, n):
        out = self.new({(0, 0): self.R.const(1)})
        for _ in range(n):
            out = out * self
        return out

    def smul(self, c):                     # a rational number
        return self.new({m: self.R.scale(c, v) for m, v in self.d.items()})

    def rmul(self, r):                     # a ring element: MvPolynomial.C r * f
        return self.new({m: self.R.mul(r, v) for m, v in self.d.items()})

    def coeff(self, i, j):
        return self.d.get((i, j), {})

    def part(self, m):                     # degreePart
        return self.new({k: v for k, v in self.d.items() if k[0] + k[1] == m})

    def through(self, m):
        return self.new({k: v for k, v in self.d.items() if k[0] + k[1] <= m})

    def du(self):
        return self.new({(i - 1, j): self.R.scale(i, c) for (i, j), c in self.d.items() if i})

    def dv(self):
        return self.new({(i, j - 1): self.R.scale(j, c) for (i, j), c in self.d.items() if j})

    def Dl(self):                          # QS.Pressure.D
        return self.new({m: self.R.D(c) for m, c in self.d.items()})

    def intv(self):                        # integralV
        return self.new({(i, j + 1): self.R.scale(Q(1, j + 1), c) for (i, j), c in self.d.items()})


class Data:
    """One PressureData on a conic of type a with its lower wave, with every other input random."""

    def __init__(self, a, rnd, wave=True, uppers=True):
        r = lambda: Q(rnd.randint(-9, 9) or 1, rnd.randint(1, 5))
        self.a = a
        self.A = Q(rnd.randint(6, 15), 5)                  # A > 1
        self.om = Q(rnd.choice([-1, 1]) * rnd.randint(1, 7), rnd.randint(2, 5))
        self.n = a * self.om
        R = self.R = Ctx(self.A, self.om)
        self.I2, self.I4, self.pp, self.pp2 = r(), r(), r(), r()
        self.j2 = r()
        self.I6, self.j4, self.pp4 = (r(), r(), r()) if uppers else (ZERO, ZERO, ZERO)
        self.b = {}
        for m in range(2, 6):
            for j in range(m + 1):
                self.b[(m - j, j)] = r() if (m < 5 or uppers) else ZERO
        self.b[(0, 3)] = ZERO                              # CompatibleOn
        self.U, self.V = (r(), r()) if wave else (ZERO, ZERO)
        # geometry: K = k^2, sigma = (Dk / k) / om, tau = I2 + (1 - a) A om - om / K
        self.k = R.kpow(1)
        self.kinv = R.kpow(-1)
        self.sigma = R.scale(1 / self.om, {(-1, 1): fmpq(1)})
        self.tau = R.add(R.const(self.I2 + (1 - a) * self.A * self.om), R.scale(-self.om, R.kpow(-2)))
        xi = R.sub(R.kpow(2), R.const(self.A))             # K - A
        eta = R.scale(-1 / self.om, {(1, 1): fmpq(1)})     # -(k Dk) / om
        self.xi, self.eta = xi, eta
        Z = [(R.const(1), {})]
        for _ in range(4):                                 # powers of Z = xi + i eta
            x, y = Z[-1]
            Z.append((R.sub(R.mul(x, xi), R.mul(y, eta)), R.add(R.mul(x, eta), R.mul(y, xi))))
        self.Z = Z
        self.modes = {}
        zero = ({}, {})
        self.modes[(1, 1)] = zero
        self.modes[(2, 2)] = self.pair((self.U, self.V), Z[1]) if a == 1 else zero
        self.modes[(3, 1)] = self.pair((self.U, self.V), Z[1]) if a == 2 else zero
        self.modes[(3, 3)] = zero
        self.quartic = ((r(), r()), (r(), r())) if uppers else ((ZERO, ZERO), (ZERO, ZERO))
        self.modes[(4, 2)] = self.pair(self.quartic[0], Z[a])           # Z^(a m / 2), m = 2
        self.modes[(4, 4)] = self.pair(self.quartic[1], Z[2 * a])       # m = 4
        self.build_sources()

    def pair(self, amp, zp):
        R = self.R
        U, V = amp
        x, y = zp
        return (R.sub(R.scale(U, x), R.scale(V, y)), R.add(R.scale(V, x), R.scale(U, y)))

    # -- QS/Defs/DiskPolynomial ------------------------------------------------------------------------------------
    def poly(self, d):
        return P(self.R, d)

    def scalar(self, c):
        return self.poly({(0, 0): self.R.const(c)})

    def axial(self, r):
        return self.poly({(0, 0): r})

    def Rot(self, f):                      # R f = u dv f - v du f
        return self.u * f.dv() - self.v * f.du()

    # -- QS/Defs/PressureSources -----------------------------------------------------------------------------------
    def build_sources(self):
        global DMAX
        keep, DMAX = DMAX, 6               # the sources are defined through degree 6; their coefficients are numbers
        one = self.R.const(1)
        self.u, self.v = self.poly({(1, 0): one}), self.poly({(0, 1): one})
        u, v = self.u, self.v
        q = self.q = u * u + v * v
        sc = self.scalar
        strength = sc(1) + u
        for m in range(2, 6):
            for j in range(m + 1):
                strength = strength + sc(self.b[(m - j, j)]) * u ** (m - j) * v ** j
        inv = self.poly({})
        for e in range(6):
            inv = inv + sc(Q((-1) ** e * (e + 1))) * (strength - sc(1)) ** e
        inv = inv.through(5)
        self.angular = sc(self.I2) + sc(self.I4) * q + sc(self.I6) * q * q
        self.speed = sc(self.n) + sc(self.j2) * q + sc(self.j4) * q * q
        slope = sc(self.pp) + sc(self.pp2) * q + sc(self.pp4) * q * q
        R = self.R
        mean2 = lambda s: sc(Q(1, 2)) * self.axial(R.add(s.coeff(2, 0), s.coeff(0, 2)))
        mean4 = lambda s: sc(Q(1, 8)) * (self.axial(s.coeff(4, 0)).smul(3) + self.axial(s.coeff(2, 2))
                                         + self.axial(s.coeff(0, 4)).smul(3))
        h2 = sc(1) - sc(self.pp / 2) * q
        mu2 = mean2(inv * h2)
        h4 = h2 + sc(Q(1, 4)) * (sc(2 * self.j2 * self.I2 - self.pp2) - sc(self.pp) * mu2) * q * q
        mu4 = mean4(inv * h4)
        combined = h4 + sc(Q(1, 6)) * (sc(2 * self.j2 * self.I4 + 4 * self.j4 * self.I2 - self.pp4)
                                       - sc(self.pp) * mu4 - sc(self.pp2) * mu2) * q * q * q
        self.longitudinal = (combined - self.speed * q * self.angular).through(6)
        self.density = (inv * combined).through(5)
        s = self.density
        f = slope * (s - sc(1) - mean2(s) * q - mean4(s) * q * q)
        Rot = self.Rot
        f1, f2, f3, f4 = f.part(1), f.part(2), f.part(3), f.part(4)
        ainv = (-Rot(f1)) - sc(Q(1, 4)) * Rot(f2) \
            - sc(Q(1, 9)) * (Rot(f3).smul(10) + Rot(Rot(Rot(f3)))) \
            - sc(Q(1, 64)) * (Rot(f4).smul(20) + Rot(Rot(Rot(f4))))
        self.particular = ((sc(1 / self.n) - sc(self.j2 / self.n ** 2) * q) * ainv).through(4)
        harm = [(sc(1), self.poly({}))]
        for _ in range(4):
            x, y = harm[-1]
            harm.append((u * x - v * y, v * x + u * y))
        self.harm = harm
        DMAX = keep

    def transported(self, j, drop=()):
        out = self.poly({})
        for m in range(1, j + 1):
            if j % 2 == m % 2 and j not in drop:
                a, b = self.modes[(j, m)]
                out = out + self.q ** ((j - m) // 2) * (self.harm[m][0].rmul(a) + self.harm[m][1].rmul(b))
        return out

    def radial(self, drop=()):
        out = self.particular
        for j in range(1, 5):
            out = out + self.transported(j, drop)
        return out

    # -- QS/Defs/PressureShape -------------------------------------------------------------------------------------
    def Xl(self, X):
        N, L, T = X
        k, tau = self.k, self.tau
        return (N.Dl() + T.rmul(k) - L.rmul(tau), L.Dl() + N.rmul(tau), self.scalar(1) + T.Dl() - N.rmul(k))

    def W(self, X):
        F = self.Xl(X)
        return tuple(F[i] + self.speed * self.Rot(X[i]) for i in range(3))

    @staticmethod
    def dot(a, b):
        return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]

    @staticmethod
    def det(a, b, c):                      # components (N, L, T)
        return (a[1] * b[2] - a[2] * b[1]) * c[0] + (a[2] * b[0] - a[0] * b[2]) * c[1] \
            + (a[0] * b[1] - a[1] * b[0]) * c[2]

    def PuPv(self, X, drop=()):
        W = self.W(X)
        Xu, Xv = tuple(c.du() for c in X), tuple(c.dv() for c in X)
        rad = self.radial(drop)
        u, v = self.u, self.v
        Pu = self.dot(W, Xu) - self.density * (u * rad - v * self.angular)
        Pv = self.dot(W, Xv) - self.density * (v * rad + u * self.angular)
        return Pu, Pv

    def euler(self, X, drop=()):
        Pu, Pv = self.PuPv(X, drop)
        return self.u * Pu + self.v * Pv

    def long_residual(self, X):
        return self.dot(self.W(X), self.Xl(X)) - self.density * self.longitudinal

    def jac_residual(self, X):
        Xu, Xv = tuple(c.du() for c in X), tuple(c.dv() for c in X)
        return self.det(Xu, Xv, self.Xl(X)) - self.density

    def terminal(self, X, m, drop=()):
        Pu, Pv = self.PuPv(X, drop)
        return (Pv.du() - Pu.dv()).part(m - 1).smul(Q(1, m + 1))

    def column(self, X, m, i, drop=()):
        return self.terminal(X, m, drop).coeff(m - 1 - i, i)

    def leading(self):
        return (self.u.rmul(self.kinv), (self.u.rmul(self.sigma) + self.v).rmul(self.k), self.poly({}))

    def before_free(self, m, X, drop=()):
        N, L, T = X
        t = self.euler(X, drop).part(m).smul(Q(1, m))
        Y = (N, L, T - t)
        a = self.long_residual(Y).part(m).rmul(self.R.scale(Q(1, 2), self.kinv))
        Z = (Y[0] + a, Y[1], Y[2])
        b = self.jac_residual(Z).part(m - 1).intv().rmul(self.k)
        return (Z[0], Z[1] - b, Z[2])

    def advance(self, m, X, drop=()):
        Y = self.before_free(m, X, drop)
        free = self.R.mul(self.R.scale(Q(m + 1) / (Q(m) * (m - 1) * self.n), self.column(Y, m, 1, drop)), self.kinv)
        return (Y[0], Y[1] + (self.u ** m).rmul(free), Y[2])

    def shapes(self, top=5, drop=()):
        out = {1: self.leading()}
        for m in range(2, top + 1):
            out[m] = self.advance(m, out[m - 1], drop)
        return out


def lean_values(path):
    """The three packed polynomials of QS/Defs/ConicFifthValues.lean, read as text."""
    src = path.read_text()
    out = {}
    for key in "HLB":
        block = src[src.index("def coeff%s " % key):]
        block = block[:block.index("]")]
        terms = []
        for sign, c, e in re.findall(r"\(Int\.(ofNat|negSucc) \(nat_lit (\d+)\), nat_lit (\d+)\)", block):
            terms.append((int(c) if sign == "ofNat" else -(int(c) + 1), int(e)))
        den = int(re.search(r"value \(point r A ω U V\) coeff%s / (\d+)" % key, src).group(1))
        out[key] = (den, terms)
    return out


def lean_eval(den, terms, x):
    total = ZERO
    for c, e in terms:
        mon, i = fmpq(c), 0
        while e:
            digit = e % 256
            if digit:
                mon = mon * x[i] ** digit   # x[i] for i >= 22 would be 0 in Lean; the lists never reach it
            e //= 256
            i += 1
        total += mon
    return total / den


def expansion(d, F, name):
    """p, q with K^10 F = p(K) + eta q(K), eta = -(k w) / om; fails if F is not of that form."""
    p, q = {}, {}
    for (e, s), c in F.items():
        if s == 0:
            assert e % 2 == 0 and e >= -20, (name, e, s)
            p[e // 2 + 10] = c
        else:                              # c k^e w = c k^(e-1) (k w) = -om c K^((e-1)/2) eta
            assert (e - 1) % 2 == 0 and e - 1 >= -20, (name, e, s)
            q[(e - 1) // 2 + 10] = -d.om * c
    rng = lambda t: (min(t) - 10, max(t) - 10) if t else None
    print("    %-4s K range even %s, odd %s" % (name, rng(p), rng(q)))
    return p, q


def run(a, seed, wave=True, uppers=True):
    rnd = random.Random(seed)
    d = Data(a, rnd, wave, uppers)
    R = d.R
    print("type %d seed %s wave %s uppers %s: A=%s om=%s n=%s I2=%s j2=%s U=%s V=%s"
          % (a, seed, wave, uppers, d.A, d.om, d.n, d.I2, d.j2, d.U, d.V), flush=True)
    for (j, m), (x, y) in d.modes.items():     # unit test: every pair is transported at m n
        assert R.add(R.D(x), R.scale(m * d.n, y)) == {} and R.sub(R.D(y), R.scale(m * d.n, x)) == {}, (j, m)
    S = d.shapes(5)
    assert d.column(S[1], 1, 0) == {}, "row 1 is the Riccati residual and must vanish on a conic"
    rows = {}
    for m in range(2, 6):
        T = d.terminal(S[m], m)
        assert T.coeff(m - 2, 1) == {}, "pivot row C_%d1" % m
        for i in range(m):
            rows[(m, i)] = T.coeff(m - 1 - i, i)
    print("    unit tests pass: transport of all six pairs, Riccati row, pivot rows C21..C51", flush=True)
    Q5 = R.scale(4 * d.n, rows[(5, 0)])
    slots = {"Q5": expansion(d, Q5, "Q5"), "C52": expansion(d, rows[(5, 2)], "C52"),
             "C53": expansion(d, rows[(5, 3)], "C53")}
    g = lambda nm, part, i: slots[nm][part].get(i, ZERO)
    A, om = d.A, d.om
    H = g("Q5", 0, 8)
    L = g("Q5", 0, 10) - 2 * om * g("C52", 0, 10) + Q(4, 3) * A * om * g("C52", 0, 11) \
        + 4 * A * om * g("C53", 1, 10) + Q(8, 3) * (3 * A * A + 1) * om * g("C52", 0, 12)
    B = g("C52", 0, 12) - (5 * A * A + 1) * g("C52", 0, 14)
    x = [A, 1 / A, om, 1 / om, d.I2, d.V, d.U, d.I4, d.pp, d.pp2, d.j2,
         d.b[(2, 0)], d.b[(1, 1)], d.b[(0, 2)], d.b[(3, 0)], d.b[(2, 1)], d.b[(1, 2)],
         d.b[(4, 0)], d.b[(3, 1)], d.b[(2, 2)], d.b[(1, 3)], d.b[(0, 4)]]
    vals = lean_values(LEAN)
    ok = True
    for key, mine in (("H", H), ("L", L)) if a == 1 else (("B", B),):
        theirs = lean_eval(*vals[key], x)
        same = mine == theirs
        ok &= same
        print("    %s: rows %s | FifthValues %s | %s" % (key, mine, theirs, "EQUAL" if same else "DIFFERENT"))
    p5 = all(rows[r] == {} for r in [(2, 0), (3, 0), (3, 2), (4, 0), (4, 2), (4, 3)])
    print("    P5 holds at this random point: %s (not needed: the identity before P5 is what is tested)" % p5,
          flush=True)
    return ok, d, rows


def increments(seed):
    """C d 4 3 - C (d.without 3) 4 3 = (3 a33 - a31) / 5, with both cubic pairs present on a type 2 conic."""
    rnd = random.Random(seed)
    d = Data(2, rnd)
    R = d.R
    d.modes[(3, 3)] = d.pair((Q(2, 3), Q(-5, 7)), d.Z[3])       # frequency 3 n = 6 om, so Z^3
    x, y = d.modes[(3, 3)]
    assert R.add(R.D(x), R.scale(3 * d.n, y)) == {} and R.sub(R.D(y), R.scale(3 * d.n, x)) == {}
    full = d.column(d.shapes(4)[4], 4, 3)
    cut = d.column(d.shapes(4, drop=(3,))[4], 4, 3, drop=(3,))
    want = R.scale(Q(1, 5), R.sub(R.scale(3, d.modes[(3, 3)][0]), d.modes[(3, 1)][0]))
    same = R.sub(R.sub(full, cut), want) == {}
    print("increment of C43 by the cubic pairs equals (3 a33 - a31)/5: %s" % same, flush=True)
    return same


if __name__ == "__main__":
    seeds = [int(s) for s in sys.argv[1:]] or [1, 2]
    good = True
    for seed in seeds:
        for a in (1, 2):
            good &= run(a, seed)[0]
    good &= run(1, 101, wave=False)[0]         # zero lower wave
    good &= run(2, 102, wave=False)[0]
    good &= increments(7)
    print("ALL EQUAL" if good else "SOME DIFFERENT")
    sys.exit(0 if good else 1)
