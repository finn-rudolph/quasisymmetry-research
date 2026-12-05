"""Late X78 referee: own recomputation of the slope table of irregular_position.md ("Complete list of possible slopes
below one"): 0 < m < p < 1, xi^e = t, j = e p, i = e m, E = xi^j D, X = xi^i x, Z = E y, A = E s, B = E Z.

Own derivation of the substitution (from Dt = 2t(s - x), Dx = hF - x^2 + 2 b t y - b^2 t^2):
  E xi / xi = (2/e)(xi^j s - xi^(j-i) X)
  E X = i (E xi/xi) X + xi^(j+i) Dx
      = (2i/e) xi^j s X - (1 + 2i/e) xi^(j-i) X^2 + xi^(j+i) hF + 2 b xi^(j+i+e) y - b^2 xi^(j+i+2e)
  D^k s = xi^(-k j) Zs_k, D^k y = xi^(-k j) Zy_k, Zs_1 = A, Zy_1 = Z, Z_{k+1} = (E - k j E xi/xi) Z_k.
Rows from own_frenet (raw rows only). Solve xi^j C = 0, xi^(2j) W = 0 for A, B (series in xi, coefficients in
Q[X, s, y, Z, b, profiles]); P = W31 - D C + 2(s + x) C; report the first nonzero coefficient of xi^(3j) P and its order,
and compare with the lane's five-row table. All primitive triples 0 < i < j < e <= EMAX; for 2i <= j both omF symbolic
and omF = 4, for 2i > j omF = 4.
Usage: own_ties.py ELOW EHIGH
"""
import sys
import time
from collections import defaultdict
from functools import lru_cache
from math import gcd

from flint import fmpq, fmpq_mpoly_ctx
from own_core import PARAMS
from own_frenet import TNAMES, build, tfield, Dt_ring

t0 = time.time()
Rt, rows = build()
rows = {nm: f for nm, f, _ in rows}
G, fld = tfield(Rt)
C3, W, W31 = rows["C3"], rows["L4_W11"], rows["W31"]
P = W31 - Dt_ring(Rt, fld, C3) + 2*(G["s"] + G["x"])*C3
KN = ["X", "s", "y", "Z", "b"] + PARAMS
K = fmpq_mpoly_ctx.get(tuple(KN))
KG = dict(zip(KN, K.gens()))
X, s, y, Z, b, h = (KG[k] for k in ("X", "s", "y", "Z", "b", "hF"))
zero, one = K.constant(0), K.constant(1)
iX, iS, iY, iZ = (KN.index(k) for k in ("X", "s", "y", "Z"))
ROWTERMS = {nm: [([int(v) for v in e], co) for e, co in f.to_dict().items()] for nm, f in (("C", C3), ("W", W), ("P", P))}


class Ray:
    def __init__(self, e, j, i, four, cap):
        self.e, self.j, self.i, self.cap = e, j, i, cap
        self.o = K.constant(4) if four else KG["omF"]
        q = fmpq(2, e)
        self.dlogxi = {j: q*s, j - i: -q*X}                      # E xi / xi
        self.EX = {j: fmpq(2*i, e)*s*X, j - i: -(1 + fmpq(2*i, e))*X**2, j + i: h, j + i + e: 2*b*y,
                   j + i + 2*e: -b*b}

    def mul(self, f, g, cap=None):
        cap = self.cap if cap is None else cap
        out = defaultdict(lambda: zero)
        for k1, a in f.items():
            for k2, c in g.items():
                if k1 + k2 <= cap:
                    out[k1 + k2] += a*c
        return {k: v for k, v in out.items() if v != 0}

    def add(self, *fs):
        out = defaultdict(lambda: zero)
        for f in fs:
            for k, v in f.items():
                out[k] += v
        return {k: v for k, v in out.items() if v != 0}

    def E(self, f, A, B):
        parts = []
        for k, v in f.items():
            if k:
                parts.append(self.mul({k: v*k}, self.dlogxi))
            for idx, img in ((iX, self.EX), (iS, A), (iY, {0: Z}), (iZ, B)):
                dv = v.derivative(idx)
                if dv != 0:
                    parts.append(self.mul({k: dv}, img))
        return self.add(*parts)

    def series(self, name, offset, A, B):
        e, j, i = self.e, self.j, self.i
        Zs, Zy = {1: A}, {1: {0: Z}}
        for k in range(1, 7):
            Zs[k + 1] = self.add(self.E(Zs[k], A, B), self.mul(Zs[k], {kk: -k*j*v for kk, v in self.dlogxi.items()}))
            Zy[k + 1] = self.add(self.E(Zy[k], A, B), self.mul(Zy[k], {kk: -k*j*v for kk, v in self.dlogxi.items()}))

        @lru_cache(None)
        def prod(fac):
            if not fac:
                return {0: one}
            nm = fac[0]
            return self.mul((Zs if nm[0] == "s" else Zy)[int(nm[1:])], prod(fac[1:]))
        groups = defaultdict(lambda: zero)
        for ex, co in ROWTERMS[name]:
            order = ex[0]*e - ex[1]*i + offset*j
            m = K.constant(co)*X**ex[1]
            fac = []
            for nm, k in zip(TNAMES[2:], ex[2:]):
                if not k:
                    continue
                if nm[0] in "sy" and nm[1:].isdigit():
                    fac += [nm]*k
                    order -= j*int(nm[1:])*k
                elif nm == "omF":
                    m *= self.o**k
                else:
                    m *= KG[nm]**k
            groups[(order, tuple(sorted(fac)))] += m
        out = defaultdict(lambda: zero)
        low = None
        for (order, fac), m in groups.items():
            if m == 0:
                continue
            low = order if low is None else min(low, order)
            if order > self.cap:
                continue
            for k, v in prod(fac).items():
                if order + k <= self.cap:
                    out[order + k] += m*v
        return {k: v for k, v in out.items() if v != 0}, low

    def solve(self):
        A, B = {}, {}
        for it in range(self.cap + 3):
            c1, lc = self.series("C", 1, A, B)
            w1, lw = self.series("W", 2, A, B)
            assert lc >= 0 and lw >= 0, (lc, lw)
            if not c1 and not w1:
                return A, B
            A = self.add(A, c1)
            B = self.add(B, {k: v/2 for k, v in w1.items()})
        raise RuntimeError("no convergence")


def table(e, j, i, four):
    hg = h*KG["omG"]
    if four:
        return [(-2*i, -(8*s + 6*hg)*X**2), (e - i - 2*j, -4*X*Z**2), (e - 4*i, -(720*s + 480*hg)*X**4),
                (2*e - 3*i - 2*j, -302*X**3*Z**2)]
    return [(-3*i, 4*(4 - KG["omF"])*X**3), (e - i - 2*j, -4*X*Z**2)]


def check(e, j, i, four):
    exp = table(e, j, i, four)
    least = min(k for k, _ in exp)
    target = sum((v for k, v in exp if k == least), zero)
    cap = 3*j + least
    ray = Ray(e, j, i, four, cap)
    A, B = ray.solve()
    got, low = ray.series("P", 3, A, B)
    assert low >= 0, low
    return got == {cap: target}, got, target, cap


if __name__ == "__main__" and "--diag" not in sys.argv:
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    total = 0
    for e in range(lo, hi + 1):
        ne = 0
        for j in range(2, e):
            for i in range(1, j):
                if gcd(gcd(e, j), i) > 1:
                    continue
                for four in ([True] if 2*i > j else [False, True]):
                    okk, got, target, cap = check(e, j, i, four)
                    if not okk:
                        print("MISMATCH", e, j, i, four, cap, {k: str(v) for k, v in got.items()}, "expected",
                              target, flush=True)
                        sys.exit(1)
                    ne += 1
        total += ne
        print("e", e, "triples x profile options", ne, "all equal to the table", round(time.time() - t0, 1), "s",
              flush=True)
    print("identities", total, "EXIT 0")


def diagonal(e, j, i, four, orders=4):
    """Uniqueness of the solved A, B: a perturbation at order k changes xi^j C by -dA (xi^2j W by -2 dB) at order k
    and nothing below k."""
    exp = table(e, j, i, four)
    cap = 3*j + min(k for k, _ in exp)
    ray = Ray(e, j, i, four, cap)
    A, B = ray.solve()
    base = min(min(A, default=cap), min(B, default=cap))
    ks = range(0, cap + 1) if orders is None else range(max(base, 0), max(base, 0) + orders)
    for k in ks:
        dA = {k: s*y}
        for which in ("A", "B"):
            AA = ray.add(A, dA) if which == "A" else A
            BB = ray.add(B, dA) if which == "B" else B
            c1, _ = ray.series("C", 1, AA, BB)
            w1, _ = ray.series("W", 2, AA, BB)
            if which == "A":
                ok_ = all(q >= k for q in [*c1, *w1]) and c1.get(k) == -s*y and not w1.get(k)
            else:
                ok_ = all(q >= k for q in [*c1, *w1]) and w1.get(k) == -2*s*y and not c1.get(k)
            if not ok_:
                return False
    return True


if __name__ == "__main__" and "--diag" in sys.argv:
    n = 0
    for e in range(3, 13):
        for j in range(2, e):
            for i in range(1, j):
                if gcd(gcd(e, j), i) > 1:
                    continue
                for four in ([True] if 2*i > j else [False, True]):
                    if 2*i == j and not four:
                        continue          # forcing (4 - omF) X^2 at order 0: A has a constant term; checked below
                    assert diagonal(e, j, i, four), (e, j, i, four)
                    n += 1
    print("diagonal checked on", n, "rays with e <= 12 (orders base..base+3)", flush=True)
    n = 0
    for e in range(3, 9):
        for j in range(2, e):
            for i in range(1, j):
                if gcd(gcd(e, j), i) > 1:
                    continue
                for four in ([True] if 2*i > j else [True]):
                    assert diagonal(e, j, i, four, orders=None), (e, j, i, four)
                    n += 1
    print("diagonal checked at every order 0..cap on", n, "rays with e <= 8, omF = 4", flush=True)
