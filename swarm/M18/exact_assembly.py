"""M18: exact-rational assembly of the vacuum witness system at stage L (bilinear terms chi x u, linear div terms,
constant -1 in the first dot row), as X3's SparseStage but with an exact Fraction harmonic basis (M16's recursion).
build(L) -> (S, R, Hx, terms, linear)."""
import sys, os
from fractions import Fraction
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'M16'))
from vj import Stage


def build(L):
    S = Stage(L, None); R = S.R
    # exact harmonic basis (free monomials with z-exponent <= 1), M16's recursion in Fractions
    H, hdeg, free = R.harmonic_basis()
    nf = len(free)
    Hx = [dict() for _ in range(nf)]
    for c, m in enumerate(free):
        Hx[c][m] = Fraction(1)
    for m in R.mons:                       # increasing total degree: dependencies come first
        a_, b_, c_ = m
        if c_ < 2:
            continue
        for col in range(nf):
            v = Fraction(0)
            for (aa, bb, fac) in ((a_ + 2, b_, (a_ + 2) * (a_ + 1)), (a_, b_ + 2, (b_ + 2) * (b_ + 1))):
                mm = (aa, bb, c_ - 2)
                if mm in Hx[col]:
                    v -= fac * Hx[col][mm]
            if v:
                Hx[col][m] = v / (c_ * (c_ - 1))
    # consistency with M16's float basis
    err = max(abs(float(Hx[c].get(m, 0)) - H[R.idx[m], c]) for c in range(nf) for m in R.mons if sum(m) <= L)
    print(f"exact harmonic basis vs M16 float: max diff {err:.1e}", flush=True)

    rows = {r: i for i, r in enumerate(S.rows)}
    terms = {}
    linear = []


    def term(row, c, u, v):
        if v:
            key = (row, c, u); terms[key] = terms.get(key, Fraction(0)) + v


    for comp in range(3):
        for uc in S.u_cols[comp]:
            m = R.mons[S.cols[uc][3]]
            if m[comp]:
                n = list(m); n[comp] -= 1
                row = rows.get(('div', sum(m) + 1, 0, R.idx[tuple(n)]))
                if row is not None:
                    linear.append((row, uc, Fraction(m[comp])))
    for cc in S.chi_cols:
        hc = S.cols[cc][2]
        for m, h in Hx[hc].items():
            for comp in range(3):
                if not m[comp]:
                    continue
                bm = list(m); bm[comp] -= 1; bv = h * m[comp]
                for uc in S.u_cols[comp]:
                    um = R.mons[S.cols[uc][3]]
                    dm = tuple(bm[j] + um[j] for j in range(3)); lev = sum(dm) + 1
                    if lev <= L:
                        term(rows[('dot', lev, 0, R.idx[dm])], cc, uc, bv)
                for adv in range(3):
                    if bm[adv]:
                        hm = bm.copy(); hm[adv] -= 1
                        for uc in S.u_cols[adv]:
                            um = R.mons[S.cols[uc][3]]
                            dm = tuple(hm[j] + um[j] for j in range(3)); lev = sum(dm) + 2
                            if lev <= L:
                                term(rows[('br', lev, comp, R.idx[dm])], cc, uc, bv * bm[adv])
                for target in range(3):
                    for uc in S.u_cols[target]:
                        um = list(R.mons[S.cols[uc][3]])
                        if not um[comp]:
                            continue
                        uv = um[comp]; um[comp] -= 1
                        dm = tuple(bm[j] + um[j] for j in range(3)); lev = sum(dm) + 2
                        if lev <= L:
                            term(rows[('br', lev, target, R.idx[dm])], cc, uc, -bv * uv)
    terms = {k: v for k, v in terms.items() if v}
    print(f"{len(terms)} bilinear terms, {len(linear)} linear terms", flush=True)


    return S, R, Hx, terms, linear
