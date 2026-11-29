"""M120: filtered Macaulay matrices of the stage-15 (ii-a) system on a line through the origin of the (b, g)-plane.

Line: kappa = 1, (b, g) = s * (B1, B0); unknowns s and the 19 jet unknowns; weights s: 1, r_k, i_k, b_k, t_k1: k.
V_D = span of the monomials of weighted degree <= D; the z-reflection gives each monomial a parity (s, i_k, b_k, t_k
odd) and each of the 29 polynomials has a definite parity, so everything splits into an even and an odd block.
Rows: m * f_j with wdeg(m) + wdeg(f_j) <= D (and m * u for extra generators u).  Row space = the filtered piece
(I)_{<=D} of the ideal (all cofactor products of degree <= D).

Functions: line_system(B1, B0), monomials(weights, D), build(...).  See lane/line_cert.py for the certificate.
"""
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hom  # noqa: E402


def line_system(B1, B0):
    """names, weights, parity flags, polys [(group, wdeg, parity, {exp: Fraction})] on the line (b, g) = s (B1, B0)."""
    names0, w0, polys0 = hom.homog29()
    idx = {n: i for i, n in enumerate(names0)}
    unk = [n for n in names0 if n not in ("k", "b", "g")]
    names = ["s"] + unk
    w = [1] + [w0[idx[n]] for n in unk]
    odd = [1] + [int(n[0] in "ibt") for n in unk]
    B1, B0 = Fraction(B1), Fraction(B0)
    polys = []
    for d, f in polys0:
        h = {}
        for m, c in f.items():
            eb, eg = m[idx["b"]], m[idx["g"]]
            c = c * B1 ** eb * B0 ** eg
            if not c:
                continue
            e = (eb + eg,) + tuple(m[idx[n]] for n in unk)
            h[e] = h.get(e, 0) + c
        h = {m: c for m, c in h.items() if c}
        if not h:
            continue
        deg = max(sum(a * b for a, b in zip(w, m)) for m in h)
        par = {sum(a * b for a, b in zip(odd, m)) % 2 for m in h}
        assert len(par) == 1
        polys.append((d, deg, par.pop(), h))
    return names, w, odd, polys


def monomials(w, D):
    """All exponent tuples of weighted degree <= D, as a dict degree -> list."""
    out = {d: [] for d in range(D + 1)}
    n = len(w)

    def rec(i, left, cur):
        if i == n:
            out[D - left].append(tuple(cur))
            return
        k = 0
        while k * w[i] <= left:
            cur.append(k)
            rec(i + 1, left - k * w[i], cur)
            cur.pop()
            k += 1
    rec(0, D, [])
    return out


def parity(m, odd):
    return sum(a * b for a, b in zip(odd, m)) % 2


def clear(f):
    """Integer multiple of f (dict of Fractions): the primitive integer polynomial."""
    from math import gcd, lcm
    den = 1
    for c in f.values():
        den = lcm(den, Fraction(c).denominator)
    g = 0
    out = {}
    for m, c in f.items():
        v = int(Fraction(c) * den)
        out[m] = v
        g = gcd(g, v)
    return {m: v // g for m, v in out.items()}


def build(gens, w, odd, D, par):
    """Rows of the filtered Macaulay matrix in parity block `par`.

    gens: list of (label, wdeg, parity, {exp: int}).  Returns cols (list of monomials, sorted by decreasing weighted
    degree, then lexicographically), index dict, rows (list of {col index: int}), row labels (label, multiplier)."""
    mons = monomials(w, D)
    cols = [m for d in range(D, -1, -1) for m in sorted(mons[d], reverse=True) if parity(m, odd) == par]
    index = {m: i for i, m in enumerate(cols)}
    rows, labels = [], []
    for label, deg, gp, f in gens:
        for d in range(0, D - deg + 1):
            for m in mons[d]:
                if (parity(m, odd) + gp) % 2 != par:
                    continue
                rows.append({index[tuple(a + b for a, b in zip(m, e))]: c for e, c in f.items()})
                labels.append((label, m))
    return cols, index, rows, labels


if __name__ == "__main__":
    names, w, odd, polys = line_system(sys.argv[1], sys.argv[2])
    D = int(sys.argv[3])
    gens = [(j, deg, par, clear(f)) for j, (d, deg, par, f) in enumerate(polys)]
    for par in (0, 1):
        cols, index, rows, labels = build(gens, w, odd, D, par)
        print(f"line ({sys.argv[1]} : {sys.argv[2]}), D = {D}, parity {par}: {len(cols)} columns, {len(rows)} rows, "
              f"{sum(map(len, rows))} nonzeros, max |entry| {max(abs(c) for r in rows for c in r.values())}")
