"""X89 referee: own symbolic four-jet ranks at the conic branch points (proof.md section 3), another formulation.

Lane (branch_rank.py): eta eliminated by an implicit series from row 0, local variables rescaled by (tcd)^4, (tcd)^8,
35 columns. Here: no elimination of eta and no rescaling; all 24 rows of the second exporter (indep_rows.py) in the
chart v=1 (u=1), local variables (a, slope, eta, h), ordinary degree <= 4, 70 columns; each row multiplied by one
monomial in t, c, d (a unit) to make its coefficients polynomial in t, c, d and the 13 profiles. Fraction-free
Gaussian elimination over Q[t,c,d,profiles] with primitive parts: the pivot count is the rank over
Q(t,c,d,profiles), so every larger minor vanishes identically. Expected dimensions 17, 10, 16, 17
(ranks 53, 60, 54, 53) for I, I+h, I+h^2, I+h^3.
Usage: indep_jets.py v|u
"""
import sys
import time
from itertools import product
from pathlib import Path

from flint import fmpq_mpoly_ctx

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from indep_rows import rows as export  # noqa: E402
from indep_checks import DEG, PROF  # noqa: E402

N = 4
RING = fmpq_mpoly_ctx.get(("t", "c", "d", *PROF))
ONE = RING.constant(1)


def monomials(n):
    return sorted((e for e in product(range(n + 1), repeat=4) if sum(e) <= n), key=lambda e: (sum(e), e[::-1]))


COLS = monomials(N)
IDX = {m: j for j, m in enumerate(COLS)}


def local_rows(R, centre):
    out = []
    for i, row in enumerate(R):
        terms = {}
        for (T, C, D, a, u, v, e, *prof), co in row.items():
            h = DEG[i] - (a + u + v + 2 * e)
            loc = (a, u if centre == "v" else v, e, h)
            if sum(loc) > N:
                continue
            terms.setdefault(loc, []).append(((T, C, D, *prof), co))
        if not terms:
            out.append({})
            continue
        mins = [min(ex[k] for lst in terms.values() for ex, _ in lst) for k in range(3)]
        vec = {}
        for loc, lst in terms.items():
            d = {}
            for ex, co in lst:
                key = (ex[0] - mins[0], ex[1] - mins[1], ex[2] - mins[2], *ex[3:])
                d[key] = d.get(key, 0) + co
            p = RING.from_dict({k: c for k, c in d.items() if c})
            if p:
                vec[IDX[loc]] = p
        assert 0 not in vec, "row does not vanish at the centre"
        out.append(vec)
    return out


def primitive(v):
    g = None
    for c in sorted(v.values(), key=len):
        g = c if g is None else g.gcd(c)
        if g.total_degree() == 0:
            return v
    return {j: c // g for j, c in v.items()}


def rank(vectors):
    piv = {}
    for v in vectors:
        v = dict(v)
        while v:
            j = min(v)
            if j not in piv:
                piv[j] = primitive(v)
                break
            p = piv[j]
            g = p[j].gcd(v[j])
            a, b = p[j] // g, v[j] // g
            w = {}
            for k in set(v) | set(p):
                c = (v[k] * a if k in v else 0 * a) - (p[k] * b if k in p else 0 * b)
                if c:
                    w[k] = c
            assert j not in w
            v = primitive(w) if w else w
    return len(piv)


def multiples(vec):
    if not vec:
        return []
    order = min(sum(COLS[j]) for j in vec)
    out = []
    for m in monomials(N - order):
        w = {}
        for j, c in vec.items():
            mm = tuple(x + y for x, y in zip(COLS[j], m))
            if sum(mm) <= N:
                w[IDX[mm]] = c
        if w:
            out.append(w)
    return out


def main():
    centre = sys.argv[1]
    t0 = time.time()
    R = export(None, log=lambda s: None)
    rows = local_rows(R, centre)
    base = [w for vec in rows for w in multiples(vec)]
    print(f"centre {centre}: {len(COLS)} columns, {len(base)} multiples  [{time.time()-t0:.0f}s]", flush=True)
    for k in range(4):
        extra = multiples({IDX[(0, 0, 0, k)]: ONE}) if k else []
        r = rank(extra + base)
        print(f"  extra h^{k}: rank {r}, dimension {len(COLS) - r}  [{time.time()-t0:.0f}s]", flush=True)


if __name__ == "__main__":
    main()
