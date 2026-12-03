"""Referee check: M137's cells partition each exponent triangle (areas add up, interiors disjoint), and on each
open cell every row has one top group (strict dominance at the centroid, >= at all vertices).

Uses M137's own refinement (cells.py) on its own group keys; the check itself (areas, pairwise intersections by
clipping, dominance) is the referee's.

    swarm/sw run M137 swarm/M137/review/partition_check.py > swarm/M137/review/partition_check.txt
"""
import sys
from fractions import Fraction as F
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
LANE = HERE.parent
sys.path.insert(0, str(LANE))
sys.path.insert(0, str(HERE))
import cells as C  # noqa: E402
import indep_run as IR  # noqa: E402  (M137 engines per family)


def poly_area(P):
    return abs(C.area(P))


def inter_area(P, Q):
    R = list(P)
    n = len(Q)
    # clip R by each edge of Q (Q ccw): keep left side
    for i in range(n):
        a, b = Q[i], Q[(i + 1) % n]
        # line through a, b: (b-a) x (p-a) >= 0, as an affine form in (u, v) with w = 1 - u - v
        cu = -(b[1] - a[1])
        cv = (b[0] - a[0])
        c0 = (b[1] - a[1]) * a[0] - (b[0] - a[0]) * a[1]
        # express c0 + cu u + cv v as cu' u + cv' v + cw (1-u-v): cw = c0, cu' = cu + c0, cv' = cv + c0
        R = C.clip(R, (cu + c0, cv + c0, c0))
        if len(R) < 3:
            return F(0)
    return poly_area(R)


def ccw(P):
    return P if C.area(P) > 0 else list(reversed(P))


def check(name, rows, tri=None):
    tri = tri or [(F(0), F(0)), (F(1), F(0)), (F(0), F(1))]
    cells = C.refine(rows, tri)
    tot = sum(poly_area(Q) for Q, _ in cells)
    ok_area = tot == poly_area(tri)
    ov = F(0)
    cs = [ccw(Q) for Q, _ in cells]
    for i in range(len(cs)):
        for j in range(i + 1, len(cs)):
            ov += inter_area(cs[i], cs[j])
    dom = True
    for Q, tops in cells:
        c = (sum(p[0] for p in Q) / len(Q), sum(p[1] for p in Q) / len(Q))
        for R in rows:
            g = tops[R.name]
            for k in R.keys:
                if k == g:
                    continue
                h = C.diff(R.h[g], R.h[k])
                if not (C.val(h, c) > 0 and all(C.val(h, p) >= 0 for p in Q)):
                    dom = False
    print(f"{name}: {len(cells)} cells, area sum {tot} = triangle {poly_area(tri)}: {ok_area}; "
          f"pairwise overlap area {ov}; single strict top on every open cell: {dom}", flush=True)
    return ok_area and ov == 0 and dom


def fam_rows(fam, hom_for, **kw):
    eng, G = IR.m137_groups(fam, **kw)
    return [C.Row(n, G[n].keys(), hom_for) for n in IR.IF.ROWS], G


if __name__ == "__main__":
    allok = True
    # (B): b_cert's homogeneous coordinates
    import b_cert
    for st2 in (False, True):
        rows, _ = fam_rows("Bh0", b_cert.hom, stage2=st2)
        tri = [(F(0), F(0)), (F(1), F(0)), (F(0), F(1))]
        if st2:
            tri = C.clip(tri, (F(4), F(0), F(-1)))
        allok &= check(f"(B) stage {2 if st2 else 1}", rows, tri)
    # (A) families: slice2d's homogeneous map per triangle
    fams = {"U": ([[(0, 0, 1), (1, 0, 0), (0, 1, 0)], [(0, 0, 1), (1, 0, 0), (0, -1, 0)]], {}),
            "U1": ([[(0, 1, 1), (1, 2, 0), (0, -1, 0)]], {}),
            "U2b": ([[(F(1, 2), F(1, 2), 1), (1, 1, 0), (0, -1, 0)]], {"barred": True}),
            "U2u": ([[(F(1, 2), F(1, 2), 1), (1, 1, 0), (0, -1, 0)]], {"barred": False}),
            "B": ([[(0, 1, 1), (-1, 0, 0), (0, -1, 0)], [(0, 1, 1), (0, -1, 0), (1, 1, 0)]], {}),
            "B2b": ([[(F(1, 2), F(1, 2), 1), (1, 1, 0), (0, -1, 0)]], {"barred": True}),
            "B2u": ([[(F(1, 2), F(1, 2), 1), (1, 1, 0), (0, -1, 0)]], {"barred": False})}
    for fam, (tris, kw) in fams.items():
        base = fam[:2] if fam.startswith(("U2", "B2")) else fam
        for ti, T in enumerate(tris):
            Gs = [tuple(F(c) for c in g) for g in T]

            def hom(key, Gs=Gs):
                a, b1, b2 = key
                lin = [F(a, 2) * g[2] + b1 * g[0] + b2 * g[1] for g in Gs]
                return (lin[1], lin[2], lin[0])
            rows, _ = fam_rows(base, hom, **kw)
            allok &= check(f"(A) {fam} triangle {ti}", rows)
    print("ALL PARTITIONS OK:", allok)
