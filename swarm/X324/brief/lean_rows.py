"""X324 brief writer, first test. Lean's own recursion against X313's 19π normalization.

Implements, line by line, the frozen Lean definitions
  QS/Defs/PressureSources.lean  (strength, invStrengthSq, angular, speed, pressureSlope, mean₂, mean₄,
                                 combined, longitudinal, density, angularInverse, particular,
                                 harmonic, transported, radial)
  QS/Defs/PressureShape.lean    (Xl, W, Pu, Pv, euler, longResidual, jacResidual, terminal, column,
                                 leading, beforeFree, free, advance, shape)
  QS/Defs/PressureRows.lean     (C, Q)
in Lean's orthonormal frame (N_f, L_f, T_f), on a conic of type a in {1, 2} (HasConicOn) with the allowed
lower wave (U + iV)Z at (2,2) (a = 1) or (3,1) (a = 2) and both quartic oscillators (a_m + i b_m) Z^(a m / 2),
m = 2, 4, every profile constant symbolic, b₀₃ symbolic as c03.

Coefficient ring: Q[b, k, k⁻¹, A, A⁻¹, ω, ω⁻¹, constants] modulo b² = 2A k² − k⁴ − 1 (b = k Dk / ω),
with D k = ω b / k, D b = 2ω (A − k²). Disk polynomials are dicts {uv-degree: homogeneous part}, truncated at
degree NMAX (Pu, Pv are needed through degree 5 at step 5; du, dv lower the degree by one).

Checks, against the X313 referee's independent derivation swarm/X313/review/disk.py (raw, b₀₃ = 0):
  1. the ten rows Q m, C m i (2 ≤ m ≤ 5) are equal, after K = k²;
  2. frame dictionary: Lean's shape m = (x/k, k y, t) with (x, y, t) the referee's shape in (N_f/k, k L_f, T_f);
  3. the rows contain only even powers of k, so they are Laurent polynomials in K = k² with basis 1, b;
  4. X313's H, L (a = 1) and B (a = 2) from Lean's Q 5, C 5 2, C 5 3 with slots [K^j b^e]: term counts,
     variables, independence of the fifth strength, I₆, j₄, pp4 and the quartic amplitudes;
  5. the dependence of H, L, B and of the rows on b₀₃;
  6. the K-power range of Q 5, C 5 2, C 5 3 (23's `Expansion` multiplies by K¹⁰).
Exit status 3 on any failure.
"""
import sys
import time
import traceback
from itertools import product
from math import comb
from pathlib import Path

from flint import fmpq as Q, fmpq_mpoly_ctx

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "X313" / "review"))
import disk  # noqa: E402  (the referee's independent derivation; its own ring)

NMAX = 6
strength_names = {m: [f"{c}{m-i}{i}" for i in range(m + 1)] for m, c in zip(range(2, 6), "bceg")}
names = "b k ki A Ai om omi u v I2 I4 I6 pp pp2 pp4 j2 j4 U V a2 b2 a4 b4".split()
names += sum(strength_names.values(), [])
ctx = fmpq_mpoly_ctx.get(names)
g = dict(zip(names, ctx.gens()))
b, k, ki, A, Ai, om, omi, u, v = (g[x] for x in "b k ki A Ai om omi u v".split())
ZERO, ONE = ctx.constant(0), ctx.constant(1)
IX = {x: i for i, x in enumerate(names)}
# Leading terms b², k·ki, A·Ai, ω·ω⁻¹ are pairwise coprime: a Gröbner basis; reduce b first.
rels = (b * b - (2 * A * k**2 - k**4 - 1), k * ki - 1, A * Ai - 1, om * omi - 1)


def normal(f):
    for r in rels:
        f = f % r
    return f


def Dc(f):
    """Arclength derivative of a coefficient (no u, v)."""
    if not f:
        return f
    return normal(f.derivative(IX["k"]) * om * b * ki - f.derivative(IX["ki"]) * om * b * ki**3
                  + f.derivative(IX["b"]) * 2 * om * (A - k**2))


assert all(not Dc(r) for r in rels)


def hom(f):
    """Split a polynomial in u, v into homogeneous parts."""
    out = {}
    for m, c in f.to_dict().items():
        d = m[IX["u"]] + m[IX["v"]]
        out.setdefault(d, {})[m] = c
    return {d: ctx.from_dict(t) for d, t in out.items() if d <= NMAX}


class P:
    """Truncated disk polynomial, Lean's `Poly` through degree NMAX."""
    def __init__(self, parts=None):
        self.p = {d: z for d, z in (parts or {}).items() if z and d <= NMAX}

    @staticmethod
    def of(f):
        return P(hom(normal(f)))

    def __add__(self, o):
        out = dict(self.p)
        for d, z in o.p.items():
            out[d] = out.get(d, ZERO) + z
        return P(out)

    def __neg__(self):
        return P({d: -z for d, z in self.p.items()})

    def __sub__(self, o):
        return self + (-o)

    def __mul__(self, o):
        if not isinstance(o, P):
            o = P.of(o * ONE)
        out = {}
        for (i, x), (j, y) in product(self.p.items(), o.p.items()):
            if i + j <= NMAX:
                out[i + j] = out.get(i + j, ZERO) + x * y
        return P({d: normal(z) for d, z in out.items()})

    __rmul__ = __mul__

    def part(self, m):
        return P({m: self.p[m]}) if m in self.p else P()

    def through(self, m):
        return P({d: z for d, z in self.p.items() if d <= m})

    def du(self):
        return P({d - 1: z.derivative(IX["u"]) for d, z in self.p.items() if d > 0})

    def dv(self):
        return P({d - 1: z.derivative(IX["v"]) for d, z in self.p.items() if d > 0})

    def R(self):
        return P({d: normal(u * z.derivative(IX["v"]) - v * z.derivative(IX["u"])) for d, z in self.p.items()})

    def D(self):
        """Lean's `D`: derivative of every coefficient (D does not touch u, v)."""
        return P({d: Dc(z) for d, z in self.p.items()})

    def coeff(self, i, j):
        z = self.p.get(i + j, ZERO)
        out = {}
        for m, c in z.to_dict().items():
            if m[IX["u"]] == i and m[IX["v"]] == j:
                t = list(m)
                t[IX["u"]] = t[IX["v"]] = 0
                out[tuple(t)] = c
        return ctx.from_dict(out)

    def integralV(self):
        out = {}
        for d, z in self.p.items():
            t = {}
            for m, c in z.to_dict().items():
                mm = list(m)
                e = mm[IX["v"]]
                mm[IX["v"]] += 1
                t[tuple(mm)] = c / (e + 1)
            out[d + 1] = ctx.from_dict(t)
        return P(out)


Pu_, Pv_ = P.of(u), P.of(v)
q = P.of(u * u + v * v)


def scalar(c):
    return P.of(c * ONE)


class Lean:
    def __init__(self, a, c03):
        self.a = a
        n = self.n = a * om
        self.ni = omi / a
        self.prof_b = lambda i, j: (ZERO if (i, j) == (0, 3) and not c03 else g[strength_names[i + j][j]])
        # HasConicOn: K = A + √(A²−1) cos(2ω(l−l₀)), σ = (Dk/k)/ω, τ = I₂ + (1−a)Aω − ω/K.
        self.sigma = normal(b * ki**2)
        self.tau = normal(g["I2"] + (1 - a) * A * om - om * ki**2)
        assert normal(Dc(k) * ki * omi - self.sigma) == 0
        # Riccati: 2τ + K Dσ + n(1/K + K(1+σ²)) = 2 I₂ (HasConicOn implies it).
        assert normal(2 * self.tau + k**2 * Dc(self.sigma)
                      + n * (ki**2 + k**2 * (1 + self.sigma**2)) - 2 * g["I2"]) == 0
        self.sources()

    # ---- PressureSources.lean ----
    def sources(self):
        G = g
        st = scalar(ONE) + Pu_
        for m in range(2, 6):
            for j in range(m + 1):
                st = st + P.of(self.prof_b(m - j, j) * u**(m - j) * v**j)
        x = st - scalar(ONE)
        acc, power = P(), scalar(ONE)
        for a_ in range(6):
            acc = acc + scalar(Q((-1)**a_ * (a_ + 1))) * power
            power = power * x
        inv = acc.through(5)
        self.angular = scalar(G["I2"]) + scalar(G["I4"]) * q + scalar(G["I6"]) * q * q
        self.speed = scalar(self.n) + scalar(G["j2"]) * q + scalar(G["j4"]) * q * q
        slope = scalar(G["pp"]) + scalar(G["pp2"]) * q + scalar(G["pp4"]) * q * q

        def mean2(s):
            return scalar(Q(1, 2)) * scalar(s.coeff(2, 0) + s.coeff(0, 2))

        def mean4(s):
            return scalar(Q(1, 8)) * scalar(3 * s.coeff(4, 0) + s.coeff(2, 2) + 3 * s.coeff(0, 4))
        h2 = scalar(ONE) - scalar(G["pp"] * Q(1, 2)) * q
        mu2 = mean2(inv * h2)
        h4 = h2 + scalar(Q(1, 4)) * (scalar(2 * G["j2"] * G["I2"] - G["pp2"]) - scalar(G["pp"]) * mu2) * q * q
        mu4 = mean4(inv * h4)
        combined = h4 + scalar(Q(1, 6)) * (scalar(2 * G["j2"] * G["I4"] + 4 * G["j4"] * G["I2"] - G["pp4"])
                                           - scalar(G["pp"]) * mu4 - scalar(G["pp2"]) * mu2) * q * q * q
        self.longitudinal = (combined - self.speed * q * self.angular).through(6)
        self.density = (inv * combined).through(5)
        s = self.density
        f = slope * (s - scalar(ONE) - mean2(s) * q - mean4(s) * q * q)
        f1, f2, f3, f4 = (f.part(i) for i in range(1, 5))
        ainv = (-f1.R()) - scalar(Q(1, 4)) * f2.R() - scalar(Q(1, 9)) * (scalar(10) * f3.R() + f3.R().R().R()) \
            - scalar(Q(1, 64)) * (scalar(20) * f4.R() + f4.R().R().R())
        particular = ((scalar(self.ni) - scalar(G["j2"] * self.ni**2) * q) * ainv).through(4)
        # Transport pairs on the conic: a + i b = (c + i s) Z^z, Z = K − A − i b.
        pairs = {(2, 2, 1): ("U", "V")} if self.a == 1 else {(3, 1, 1): ("U", "V")}
        pairs[(4, 2, self.a)] = ("a2", "b2")
        pairs[(4, 4, 2 * self.a)] = ("a4", "b4")
        radial = particular
        for (j, m, z), (cn, sn) in pairs.items():
            re, im = ONE * 0, ONE * 0
            # (c + i s) Z^z, Z = X − i b with X = k² − A
            X = k**2 - A
            zr, zi = ONE, ZERO
            for _ in range(z):
                zr, zi = normal(zr * X + zi * b), normal(zi * X - zr * b)
            re = normal(G[cn] * zr - G[sn] * zi)
            im = normal(G[cn] * zi + G[sn] * zr)
            # OscillatesOn: D a = −m n b, D b = m n a
            assert normal(Dc(re) + m * self.n * im) == 0 and normal(Dc(im) - m * self.n * re) == 0
            hr, hi = ONE, ZERO
            for _ in range(m):
                hr, hi = u * hr - v * hi, v * hr + u * hi
            radial = radial + P.of((u * u + v * v)**((j - m) // 2) * (re * hr + im * hi))
        self.radial = radial

    # ---- PressureShape.lean ----
    def Xl(self, X):
        N, L, T = X
        return (N.D() + T * k - L * self.tau, L.D() + N * self.tau, scalar(ONE) + T.D() - N * k)

    def W(self, X):
        F = self.Xl(X)
        return tuple(Fi + self.speed * Xi.R() for Fi, Xi in zip(F, X))

    @staticmethod
    def dot(a, c):
        return a[0] * c[0] + a[1] * c[1] + a[2] * c[2]

    @staticmethod
    def det(a, c, e):
        return (a[1] * c[2] - a[2] * c[1]) * e[0] + (a[2] * c[0] - a[0] * c[2]) * e[1] + \
            (a[0] * c[1] - a[1] * c[0]) * e[2]

    def Pu(self, X):
        Xu = tuple(z.du() for z in X)
        return self.dot(self.W(X), Xu) - self.density * (Pu_ * self.radial - Pv_ * self.angular)

    def Pv(self, X):
        Xv = tuple(z.dv() for z in X)
        return self.dot(self.W(X), Xv) - self.density * (Pv_ * self.radial + Pu_ * self.angular)

    def euler(self, X):
        return Pu_ * self.Pu(X) + Pv_ * self.Pv(X)

    def longResidual(self, X):
        return self.dot(self.W(X), self.Xl(X)) - self.density * self.longitudinal

    def jacResidual(self, X):
        return self.det(tuple(z.du() for z in X), tuple(z.dv() for z in X), self.Xl(X)) - self.density

    def terminal(self, X, m):
        return scalar(Q(1, m + 1)) * (self.Pv(X).du() - self.Pu(X).dv()).part(m - 1)

    def column(self, X, m, i):
        return self.terminal(X, m).coeff(m - 1 - i, i)

    def leading(self):
        return (P.of(ki * u), P.of(k * (self.sigma * u + v)), P())

    def beforeFree(self, m, X):
        t = scalar(Q(1, m)) * self.euler(X).part(m)
        Y = (X[0], X[1], X[2] - t)
        aa = scalar(ki / 2) * self.longResidual(Y).part(m)
        Z = (Y[0] + aa, Y[1], Y[2])
        bb = scalar(k) * self.jacResidual(Z).part(m - 1).integralV()
        return (Z[0], Z[1] - bb, Z[2])

    def free(self, m, X):
        return normal(self.column(X, m, 1) * (m + 1) * ki * self.ni / (m * (m - 1)))

    def advance(self, m, X):
        Y = self.beforeFree(m, X)
        return (Y[0], Y[1] + P.of(self.free(m, Y) * u**m), Y[2])

    def run(self):
        self.shape = {1: self.leading()}
        self.rows = {}
        for m in range(2, 6):
            self.shape[m] = self.advance(m, self.shape[m - 1])
            X = self.shape[m]
            c = {i: normal(self.column(X, m, i)) for i in range(m)}
            assert not c[1], "pivot column"
            self.rows[f"Q{m}"] = normal((m - 1) * self.n * c[0])
            for i in range(2, m):
                self.rows[f"C{m}{i}"] = c[i]
        return self


# ---- translation between the rings ----
def to_lean(f):
    """Referee ring (b K Ki ...) -> this ring, K = k²."""
    out = ZERO
    for m, c in f.to_dict().items():
        t = ONE * c
        for name, e in zip(disk.names, m):
            if e:
                t *= {"K": k**2, "Ki": ki**2}.get(name, g.get(name, None)) ** e
        out += t
    return normal(out)


def odd_k(f):
    return any((m[IX["k"]] + m[IX["ki"]]) % 2 for m in f.to_dict())


def K_form(f):
    """Even powers of k as K = k², Ki = 1/K. Returns dict (j, e) -> coefficient polynomial."""
    out = {}
    for m, c in f.to_dict().items():
        assert (m[IX["k"]] + m[IX["ki"]]) % 2 == 0 and m[IX["b"]] <= 1
        j = (m[IX["k"]] - m[IX["ki"]]) // 2
        t = list(m)
        t[IX["k"]] = t[IX["ki"]] = t[IX["b"]] = 0
        out.setdefault((j, m[IX["b"]]), {})[tuple(t)] = c
    return {key: ctx.from_dict(z) for key, z in out.items()}


def slot(f, j, e=0):
    return K_form(f).get((j, e), ZERO)


def tests(a, rows):
    Q5, C2, C3 = rows["Q5"], rows["C52"], rows["C53"]
    if a == 2:
        return {"B": normal(slot(C2, 2) - (5 * A * A + 1) * slot(C2, 4))}
    return {"H": slot(Q5, -2),
            "L": normal(slot(Q5, 0) + om * (-2 * slot(C2, 0) + 4 * A * slot(C2, 1) / 3
                                             + 8 * (3 * A * A + 1) * slot(C2, 2) / 3 - 4 * A * slot(C3, 0, 1)))}


def variables(f):
    return [x for x, d in zip(names, f.degrees()) if d > 0]


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    erased = strength_names[5] + "I6 j4 pp4 a2 b2 a4 b4".split()
    for a in (1, 2):
        t0 = time.time()
        lean = Lean(a, c03=True).run()
        t1 = time.time()
        ref = disk.Frenet(a)
        for m in range(2, 6):
            ref.solve(m)
        print(f"a = {a}: Lean recursion {t1 - t0:.1f}s, referee {time.time() - t1:.1f}s")
        # 5. b₀₃ dependence, then set b₀₃ = 0 (CompatibleOn) for the comparison.
        c03 = g["c03"]
        dep = [key for key, r in lean.rows.items() if r.derivative(IX["c03"])]
        print("  rows depending on b03:", dep)
        tc = tests(a, lean.rows)
        print("  tests depending on b03:", [key for key, z in tc.items() if z.derivative(IX["c03"])])
        rows0 = {key: normal(r.compose(*[ZERO if x == "c03" else g[x] for x in names])) for key, r in lean.rows.items()}
        # 1. rows equal
        for key, r in ref.rows.items():
            assert normal(rows0[key] - to_lean(disk.normal(r))) == 0, key
        print("  1. all ten rows equal the referee's:", sorted(ref.rows))
        # 2. frame dictionary, with b₀₃ = 0
        lean0 = Lean(a, c03=False).run()
        for m in range(1, 6):
            x, y, t = (to_lean(z) for z in ref.shape[m])
            N, L, T = (c.p.get(m, ZERO) for c in lean0.shape[m])
            assert all(c.through(m - 1).p == lean0.shape[m - 1][i].p for i, c in enumerate(lean0.shape[m])) if m > 1 else True
            assert normal(N - ki * x) == 0 and normal(L - k * y) == 0 and normal(T - t) == 0, m
        print("  2. Lean shape m = (x/k, k y, t) for m = 1..5")
        # 3. even powers of k in the rows; odd powers in N and L components
        assert not any(odd_k(r) for r in lean.rows.values())
        print("  3. rows have only even powers of k; shape N has odd:",
              all(odd_k(lean0.shape[m][0].p[m]) for m in range(1, 6)))
        # 4. tests
        for key, z in tests(a, rows0).items():
            assert not any(z.derivative(IX[x]) for x in erased), key
            print(f"  4. {key}: {len(z)} terms, variables {variables(z)}")
        # 6. K-power ranges
        for key in ("Q5", "C52", "C53"):
            js = [j for (j, e) in K_form(rows0[key])]
            print(f"  6. {key}: K powers {min(js)}..{max(js)}, {len(rows0[key])} terms")
    print("PASS. Lean's literal recursion gives the referee's rows; X313's tests in Lean's normalization.")


if __name__ == "__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
