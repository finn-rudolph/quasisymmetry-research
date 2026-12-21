from fractions import Fraction as Fr
from qs import MP

def rref_equations(eqs):
    """eqs: list of MP. Treat distinct monomials as independent unknowns (constant monomial last);
    return reduced row echelon list of dicts {monomial: coeff}."""
    monos = set()
    for e in eqs:
        monos |= set(e.d)
    # order: higher-degree / lexicographic first, constant last
    monos = sorted(monos, key=lambda k: (-sum(e for _, e in k), k))
    idx = {m: i for i, m in enumerate(monos)}
    rows = []
    for e in eqs:
        r = [Fr(0)] * len(monos)
        for m, c in e.d.items():
            r[idx[m]] = c
        rows.append(r)
    piv = []
    rnk = 0
    for col in range(len(monos)):
        p = None
        for i in range(rnk, len(rows)):
            if rows[i][col] != 0:
                p = i; break
        if p is None:
            continue
        rows[rnk], rows[p] = rows[p], rows[rnk]
        pv = rows[rnk][col]
        rows[rnk] = [x / pv for x in rows[rnk]]
        for i in range(len(rows)):
            if i != rnk and rows[i][col] != 0:
                f = rows[i][col]
                rows[i] = [x - f * y for x, y in zip(rows[i], rows[rnk])]
        piv.append(col)
        rnk += 1
    out = []
    for i in range(rnk):
        out.append(MP({monos[j]: rows[i][j] for j in range(len(monos)) if rows[i][j] != 0}))
    return out, monos

def subs(mp, env):
    """substitute {name: MP or Fr} into MP"""
    tot = MP()
    for k, c in mp.d.items():
        term = MP.const(c)
        for nm, e in k:
            v = env.get(nm)
            if v is None:
                v = MP.sym(nm)
            v = MP.lift(v)
            for _ in range(e):
                term = term * v
        tot = tot + term
    return tot
