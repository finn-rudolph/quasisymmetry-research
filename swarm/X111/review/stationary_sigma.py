"""Referee check of `stationarySlope_chart_rows` (X111), independent of the lane's face script.

Run from the repository root: swarm/sw run X111 swarm/X111/review/stationary_sigma.py

Method (different from swarm/X111/stationary_faces.py, which takes weighted faces with sympy from M146's
field.txt): parse the frozen tables of lean/QS/Data/TStar4.lean directly (own decoder of the bijective base-24
codes of QS/Defs/TStarTerms.lean), give the fourteen constants, A and C random rational values, and build in
exact rational arithmetic
  E      = eta solved from D(u) + 4 D(c) = 0 (side a) or D(v) + 4 D(d) = 0 (side b),
  W_full = sum_x dE/dx * D_x - D_eta, then eta -> E   (the differentiated field row, chain rule in the chart),
  R_full = R0_Xi with eta -> E.
Then substitute the stationary coordinates in terms of T = t, S = Dt and the normalized free velocity X:
  side a: a = A, c = C/T, u = 2A - 4C/T, d = (S - 2C + 2AT + dl T^2)/(2T), v = C X/T
  side b: a = A - dl T, d = C/T, v = 2A - 4C/T, c = (S - 2C + 2AT - dl T^2)/(2T), u = C X/T
at S = 4C (the lemma's sigma: T -> 0, S -> 4C), expanding 1/d (side a) or 1/c (side b) as a power series in T.
The lowest T-coefficient of each, a polynomial in X, is sigma of the cleared polynomial (up to the nonzero factor
(2C)^M from clearing). The lemma asks: sigma(p) = a (X-12)(X-8), sigma(q) = b (X-4)(X^2+2X-64), p of X-degree <= 2.
"""
from fractions import Fraction
from pathlib import Path
import random
import re
import sys

ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT / "lean/QS/Data/TStar4.lean"
CHART = ("t", "c", "d", "a", "u", "v", "e")
T_, C_, D_, A_, U_, V_, E_ = range(7)


def load_tables():
    text = DATA.read_text()
    chunks = dict(re.findall(r"def (\w+_terms\d+) : List .*? :=\s*\[(.*?)\]", text, re.S))
    out = {}
    for name in ("D_t", "D_c", "D_d", "D_a", "D_u", "D_v", "D_e", "R0_Xi"):
        num, den, parts = re.search(
            rf"def {name} : TermTable where\s*scale := (\d+) / (\d+)\s*chunks := \[(.*?)\]", text, re.S).groups()
        scale = Fraction(int(num), int(den))
        terms = []
        for part in parts.replace(",", " ").split():
            for coeff, code in re.findall(r"\((-?\d+), (\d+)\)", chunks[part]):
                n, letters = int(code), []
                while n:  # factors (n+1) = n % 24 :: factors (n / 24)
                    letters.append((n - 1) % 24)
                    n = (n - 1) // 24
                terms.append((scale * int(coeff), letters))
        out[name] = terms
    return out


def to_chart(terms, consts):
    """letters 0-6 t c d a u v e, 7-9 ti ci di, 10-23 the constants (given values)."""
    poly = {}
    for coeff, letters in terms:
        ex = [0] * 7
        val = Fraction(coeff)
        for j in letters:
            if j < 7:
                ex[j] += 1
            elif j < 10:
                ex[j - 7] -= 1
            else:
                val *= consts[j - 10]
        key = tuple(ex)
        poly[key] = poly.get(key, 0) + val
        if poly[key] == 0:
            del poly[key]
    return poly


def padd(p, q, s=1):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, 0) + s * v
        if r[k] == 0:
            del r[k]
    return r


def pmul(p, q):
    r = {}
    for k1, v1 in p.items():
        for k2, v2 in q.items():
            k = tuple(a + b for a, b in zip(k1, k2))
            r[k] = r.get(k, 0) + v1 * v2
    return {k: v for k, v in r.items() if v != 0}


def pdiff(p, i):
    r = {}
    for k, v in p.items():
        if k[i]:
            kk = list(k)
            kk[i] -= 1
            r[tuple(kk)] = r.get(tuple(kk), 0) + v * k[i]
    return {k: v for k, v in r.items() if v != 0}


def subst_eta(p, E):
    """replace eta (index 6) by the eta-free polynomial E."""
    powers = [{(0,) * 7: Fraction(1)}]
    out = {}
    for k, v in p.items():
        n = k[E_]
        while len(powers) <= n:
            powers.append(pmul(powers[-1], E))
        base = {k[:6] + (0,): v}
        out = padd(out, pmul(base, powers[n]))
    return out


# ---- truncated power series in T with polynomial-in-X coefficients: dict (Torder, Xdeg) -> Fraction.
# Each image is T^shift * (relative power series); a monomial of total shift m0 is computed to relative
# precision PREC - m0, so every coefficient of absolute order < PREC is exact.
PREC = None
INVLEN = 80  # length of the series 1/d (side a) or 1/c (side b)


def smul(p, q, rel):
    r = {}
    for (a1, b1), v1 in p.items():
        for (a2, b2), v2 in q.items():
            if a1 + a2 >= rel:
                continue
            k = (a1 + a2, b1 + b2)
            r[k] = r.get(k, 0) + v1 * v2
    return {k: v for k, v in r.items() if v != 0}


def series_inverse(q, order):
    """q a power series in T (X-free) with q(0) != 0; returns 1/q to T^order (exclusive)."""
    q0 = q[(0, 0)]
    inv = {0: 1 / q0}
    for n in range(1, order):
        s = sum(q.get((j, 0), 0) * inv[n - j] for j in range(1, n + 1))
        inv[n] = -s / q0
    return {(n, 0): v for n, v in inv.items() if v != 0}


def substitute(p, images):
    """images[i] = ((shift, rel), (shift, rel) or None): T^shift * rel for x_i and for 1/x_i."""
    shifts = []
    for k in p:
        assert k[E_] == 0
        m0 = 0
        for i in range(6):
            if k[i] > 0:
                m0 += k[i] * images[i][0][0]
            elif k[i] < 0:
                assert images[i][1] is not None, i
                m0 += -k[i] * images[i][1][0]
        shifts.append(m0)
    rmax = PREC - min(shifts)
    assert rmax <= INVLEN, (rmax, INVLEN)
    caches = [({}, {}) for _ in range(6)]

    def power(i, sgn, n):
        cache = caches[i][sgn]
        if n not in cache:
            base = images[i][sgn][1]
            r = {(0, 0): Fraction(1)}
            for _ in range(n):
                r = smul(r, base, rmax)
            cache[n] = r
        return cache[n]

    out = {}
    for (k, v), m0 in zip(p.items(), shifts):
        rel = PREC - m0
        if rel <= 0:
            continue
        term = {(0, 0): v}
        for i in range(6):
            if k[i] > 0:
                term = smul(term, power(i, 0, k[i]), rel)
            elif k[i] < 0:
                term = smul(term, power(i, 1, -k[i]), rel)
        for (a, b), vv in term.items():
            key = (a + m0, b)
            out[key] = out.get(key, 0) + vv
    return {k: v for k, v in out.items() if v != 0}


def lowest(series):
    m = min(a for (a, _) in series)
    coeffs = {}
    for (a, b), v in series.items():
        if a == m:
            coeffs[b] = v
    deg = max(coeffs)
    return m, [coeffs.get(j, Fraction(0)) for j in range(deg + 1)]  # ascending


def run(side, consts, A, C, prec):
    global PREC
    PREC = prec
    dl = consts[0]
    tab = load_tables.cache
    F = {name: to_chart(tab[f"D_{name}"], consts) for name in ("t", "c", "d", "a", "u", "v", "e")}
    R0 = to_chart(tab["R0_Xi"], consts)
    stat, pos, free = ("u", "c", "v") if side == "a" else ("v", "d", "u")
    eta_key = (0, 0, 0, 0, 0, 0, 1)
    sign = F[stat][eta_key]
    assert sign in (1, -1) and all(k[E_] == 0 for k in F[stat] if k != eta_key)
    assert all(k[E_] == 0 for k in F[pos])
    rest = {k: v for k, v in F[stat].items() if k != eta_key}
    # D(stat) = -4 D(pos) on the stationary prime: sign*eta + rest + 4 F_pos = 0
    E = {k: -v / sign for k, v in padd(rest, F[pos], 4).items()}
    W = {k: -v for k, v in F["e"].items()}
    for i, name in enumerate(("t", "c", "d", "a", "u", "v")):
        W = padd(W, pmul(pdiff(E, i), F[name]))
    W = subst_eta(W, E)
    R = subst_eta(R0, E)
    vdeg_W = max((k[CHART.index(free)] for k in W), default=0)
    # images at S = 4C
    one = Fraction(1)
    unit = {(0, 0): one}
    if side == "a":
        q = {(0, 0): 2 * C, (1, 0): 2 * A, (2, 0): dl}          # 2 T d at S = 4C
        img = {
            "t": ((1, unit), (-1, unit)),
            "c": ((-1, {(0, 0): C}), (1, {(0, 0): 1 / C})),
            "d": ((-1, {k: v / 2 for k, v in q.items()}), (1, {k: 2 * v for k, v in series_inverse(q, INVLEN).items()})),
            "a": ((0, {(0, 0): A}), None),
            "u": ((-1, {(0, 0): -4 * C, (1, 0): 2 * A}), None),
            "v": ((-1, {(0, 1): C}), None),
        }
    else:
        q = {(0, 0): 2 * C, (1, 0): 2 * A, (2, 0): -dl}         # 2 T c at S = 4C
        img = {
            "t": ((1, unit), (-1, unit)),
            "c": ((-1, {k: v / 2 for k, v in q.items()}), (1, {k: 2 * v for k, v in series_inverse(q, INVLEN).items()})),
            "d": ((-1, {(0, 0): C}), (1, {(0, 0): 1 / C})),
            "a": ((0, {(0, 0): A, (1, 0): -dl}), None),
            "v": ((-1, {(0, 0): -4 * C, (1, 0): 2 * A}), None),
            "u": ((-1, {(0, 1): C}), None),
        }
    images = [img[n] for n in ("t", "c", "d", "a", "u", "v")]
    sW = substitute(W, images)
    sR = substitute(R, images)
    return vdeg_W, lowest(sW), lowest(sR)


load_tables.cache = load_tables()


def normalized(cs):
    lead = cs[-1]
    return [c / lead for c in cs], lead


def main():
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 20261210)
    target_W = [Fraction(96), Fraction(-20), Fraction(1)]               # (X-12)(X-8)
    target_R = [Fraction(256), Fraction(-72), Fraction(-2), Fraction(1)]  # (X-4)(X^2+2X-64)
    ok = True
    for draw in range(3):
        consts = [Fraction(rng.randint(-9, 9) or 1, rng.randint(1, 7)) for _ in range(14)]
        A = Fraction(rng.randint(-9, 9), rng.randint(1, 5))
        C = Fraction(rng.randint(1, 9) * rng.choice((-1, 1)), rng.randint(1, 5))
        for side in ("a", "b"):
            res = {}
            for prec in (8, 14):
                res[prec] = run(side, consts, A, C, prec)
            assert res[8] == res[14], "truncation changed the lowest coefficients"
            vdeg, (mW, cW), (mR, cR) = res[14]
            nW, lW = normalized(cW)
            nR, lR = normalized(cR)
            good = vdeg <= 2 and nW == target_W and nR == target_R
            ok &= good
            print(f"draw {draw} side {side}: C={C} A={A} dl={consts[0]}  free-velocity degree of W_full = {vdeg}")
            print(f"  W_full lowest T-order {mW}: lead coeff {lW} = C^3 * {lW / C**3}; monic coeffs {[str(c) for c in nW]}")
            print(f"  R0     lowest T-order {mR}: lead coeff {lR} = C^4 * {lR / C**4}; monic coeffs {[str(c) for c in nR]}")
            print(f"  matches a(X-12)(X-8) and b(X-4)(X^2+2X-64): {good}")
    print("ALL MATCH" if ok else "MISMATCH")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
