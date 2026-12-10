"""Referee check of the identities behind `typeII_canonical_row_coefficients` (X111), M176 Lemma I.

Run from the repository root: swarm/sw run X111 swarm/X111/review/typeII_lemmaI.py [seed]

Own engine: exact truncated Laurent series in p over the rationals with precision tracking; the frozen tables
of lean/QS/Data/TStar4.lean (own decoder). The canonical chart (b400eeac_place.md §6, Lemma I): t = -p^2/4,
D = V d/dp, V = 1 + v1 p + ..., x = x0 + x1 p + ..., c - d = w0 + w1 p + ..., c + d = V/p + x, a = x - dl t/2,
u = Dc/c - sigma, v = Dd/d + sigma, eta = Du - (D_u without its eta term). Random rational values for the series
coefficients and the fourteen constants (the identities are polynomial in them). Checks
  (i)  [p^-4] R1 = -60 v1
  (ii) at v1 = 0: 2 [p^0](Dv - D_v) - [p^-3] R1 / 12 + [p^0](Da - D_a) = 2 x0^2 - hF.
On a germ (IsGerm) the residuals Dv - D_v and Da - D_a vanish, which gives the two conclusions of the lemma.
"""
from fractions import Fraction
from pathlib import Path
import random
import re
import sys

ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT / "lean/QS/Data/TStar4.lean"
BIG = 10 ** 6  # precision of an exact (finite) series


def load(name):
    text = DATA.read_text()
    chunks = dict(re.findall(r"def (\w+_terms\d+) : List .*? :=\s*\[(.*?)\]", text, re.S))
    num, den, parts = re.search(
        rf"def {name} : TermTable where\s*scale := (\d+) / (\d+)\s*chunks := \[(.*?)\]", text, re.S).groups()
    scale = Fraction(int(num), int(den))
    terms = []
    for part in parts.replace(",", " ").split():
        for coeff, code in re.findall(r"\((-?\d+), (\d+)\)", chunks[part]):
            n, letters = int(code), []
            while n:
                letters.append((n - 1) % 24)
                n = (n - 1) // 24
            terms.append((scale * int(coeff), letters))
    return terms


class S:
    """Laurent series: coefficients dict order -> Fraction, exact below the exclusive precision prec."""

    def __init__(self, c, prec=BIG):
        self.c = {k: Fraction(v) for k, v in c.items() if v != 0 and k < prec}
        self.prec = prec

    def low(self):
        return min(self.c) if self.c else self.prec

    def __add__(self, o):
        o = o if isinstance(o, S) else S({0: o})
        r = dict(self.c)
        for k, v in o.c.items():
            r[k] = r.get(k, 0) + v
        return S(r, min(self.prec, o.prec))

    __radd__ = __add__

    def __neg__(self):
        return S({k: -v for k, v in self.c.items()}, self.prec)

    def __sub__(self, o):
        return self + (-(o if isinstance(o, S) else S({0: o})))

    def __rsub__(self, o):
        return (-self) + o

    def __mul__(self, o):
        if not isinstance(o, S):
            return S({k: v * o for k, v in self.c.items()}, self.prec)
        prec = min(self.prec + o.low(), o.prec + self.low())
        r = {}
        for k1, v1 in self.c.items():
            for k2, v2 in o.c.items():
                if k1 + k2 < prec:
                    r[k1 + k2] = r.get(k1 + k2, 0) + v1 * v2
        return S(r, prec)

    __rmul__ = __mul__

    def inv(self):
        m = self.low()
        assert m < self.prec and self.c[m] != 0
        rel = self.prec - m
        a0 = self.c[m]
        b = {0: 1 / a0}
        for n in range(1, rel):
            b[n] = -sum(self.c.get(m + j, 0) * b[n - j] for j in range(1, n + 1)) / a0
        return S({n - m: v for n, v in b.items()}, rel - m)

    def deriv(self):
        return S({k - 1: k * v for k, v in self.c.items() if k != 0}, self.prec - 1)

    def coeff(self, k):
        assert k < self.prec, (k, self.prec)
        return self.c.get(k, Fraction(0))


def evaluate(terms, letters, cache):
    total = S({}, BIG)
    for coeff, word in terms:
        counts = {}
        for j in word:
            counts[j] = counts.get(j, 0) + 1
        term = S({0: coeff})
        for j, e in counts.items():
            key = (j, e)
            if key not in cache:
                r = S({0: 1})
                for _ in range(e):
                    r = r * letters[j]
                cache[key] = r
            term = term * cache[key]
        total = total + term
    return total


def chart(consts, vs, xs, ws, rel=24):
    dl, hF = consts[0], consts[1]
    p = S({1: 1})
    V = S({i: v for i, v in enumerate(vs)})
    x = S({i: v for i, v in enumerate(xs)})
    y = S({i: v for i, v in enumerate(ws)})
    t = S({2: Fraction(-1, 4)})
    D = lambda f: V * f.deriv()
    s = V * S({-1: 1}) + x
    c = (s + y) * Fraction(1, 2)
    d = (s - y) * Fraction(1, 2)
    a = x - t * (dl / 2)
    sigma = t * dl + (c - d) * 2
    ci = S(c.c, c.low() + rel).inv()
    di = S(d.c, d.low() + rel).inv()
    ti = S({-2: -4})
    u = D(c) * ci - sigma
    v = D(d) * di + sigma
    base = {0: t, 1: c, 2: d, 3: a, 4: u, 5: v, 7: ti, 8: ci, 9: di}
    for j in range(14):
        base[10 + j] = S({0: consts[j]})
    Du_terms = [(cf, w) for cf, w in load("D_u") if w != [6]]
    assert len(Du_terms) == len(load("D_u")) - 1
    letters = dict(base)
    letters[6] = S({}, BIG)  # eta does not occur in Du_terms
    Ru = evaluate(Du_terms, letters, {})
    eta = D(u) - Ru
    letters[6] = eta
    return letters, D, a, v, consts


def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    rng = random.Random(seed)
    R1 = load("R1_W12")
    Dv_tab, Da_tab = load("D_v"), load("D_a")
    rnd = lambda: Fraction(rng.randint(-9, 9), rng.randint(1, 6))
    ok = True
    for trial in range(2):
        consts = [rnd() or Fraction(1) for _ in range(14)]
        xs = [rnd() for _ in range(10)]
        ws = [rnd() for _ in range(10)]
        for v1zero in (False, True):
            vs = [Fraction(1), Fraction(0) if v1zero else rnd()] + [rnd() for _ in range(8)]
            letters, D, a, v, _ = chart(consts, vs, xs, ws)
            r1 = evaluate(R1, letters, {})
            assert r1.prec > 0, r1.prec
            low = r1.low()
            c4, c3 = r1.coeff(-4), r1.coeff(-3)
            line = f"seed {seed} trial {trial} v1={vs[1]}: lowest order of R1 = {low}; [p^-4]R1 = {c4}, -60 v1 = {-60 * vs[1]}"
            ok &= (c4 == -60 * vs[1]) and low >= -4
            if v1zero:
                cache = {}
                resv = D(v) - evaluate(Dv_tab, letters, cache)
                resa = D(a) - evaluate(Da_tab, letters, cache)
                lhs = 2 * resv.coeff(0) - c3 / 12 + resa.coeff(0)
                rhs = 2 * xs[0] ** 2 - consts[1]
                line += f"; (ii) lhs = {lhs}, 2x0^2 - hF = {rhs}"
                ok &= lhs == rhs
            print(line)
    print("ALL MATCH" if ok else "MISMATCH")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
