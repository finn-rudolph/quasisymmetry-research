"""Strata (open cells, open edges, vertices) of the common top-group refinement, with each row's face on them.

The face of a row on a stratum is the sum of its groups that attain the maximal order there, read at the limits
(corrections set to zero).  'corr' tells whether a tied group contains a correction symbol.
"""
from fractions import Fraction as F

import sympy as sp

from cells import Row, refine, strata, val


def analyse(E, S, want, hom, tri, to_rq, syms):
    G = {n: E.groups(S[n]) for n in want}
    rows = [Row(n, G[n].keys(), hom) for n in want]
    cells = refine(rows, tri)
    edges, verts = strata(cells)
    out = []

    def faces_at(p):
        res = {}
        for R in rows:
            ts = R.tops(p)
            f = sum((E.to_sympy(G[R.name][k], drop_corr=True, syms=syms) for k in ts), sp.Integer(0))
            res[R.name] = (tuple(sorted(ts)), sp.expand(f), any(E.has_corr(G[R.name][k]) for k in ts))
        return res

    for Q, tops in cells:
        c = (sum(p[0] for p in Q) / len(Q), sum(p[1] for p in Q) / len(Q))
        out.append(("cell", Q, faces_at(c)))
    for a, b in edges:
        m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        out.append(("edge", (a, b), faces_at(m)))
    for p in verts:
        out.append(("vertex", p, faces_at(p)))
    return out, G
