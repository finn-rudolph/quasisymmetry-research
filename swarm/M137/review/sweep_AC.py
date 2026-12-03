"""Referee: one representative point in EVERY stratum of every (A) and (C) family used by M137 (cells, edges,
vertices of the refined exponent triangles, inside the family's domain): the referee's own faces (section K = 1,
indep_faces.py / indep_C.py) against M137's faces at that point (order and polynomial, all six rows).

    swarm/sw run M137 swarm/M137/review/sweep_AC.py > swarm/M137/review/sweep_AC.txt
"""
import sys
import time
from fractions import Fraction as F
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))
import indep_run as IR  # noqa: E402
import indep_C as IC  # noqa: E402
import redecide_C as RC  # noqa: E402
import slice2d  # noqa: E402
from cells import Row, refine, strata  # noqa: E402

IF = IR.IF
t0 = time.time()


import engine as M_engine  # noqa: E402


def tops_at(G, pt, sign):
    """top-group tuple at the exponent point pt (sign 1: max k-order, (A); sign -1: (C), rho-exponents)."""
    ev = list(pt) if sign == 1 else [-pt[0], -pt[1]]
    out = []
    for n in IF.ROWS:
        o = {k: M_engine.order(k, ev) for k in G[n]}
        best = max(o.values()) if sign == 1 else min(o.values())
        out.append(frozenset(k for k, v in o.items() if v == best))
    return tuple(out)


def small_point(G, kind, ec, ec2, domain, sign):
    """a point with small denominators in the same stratum as ec (same top tuple): ec rounded to 1/D for
    D = 1, 2, ... (cells: both coordinates; edges: along the edge's line through ec and ec2).  Vertices as they are."""
    if kind == "vertex":
        return ec
    T = tops_at(G, ec, sign)
    import math
    for D in range(1, 400):
        if kind == "cell":
            xs = {F(math.floor(ec[0] * D), D), F(math.ceil(ec[0] * D), D)}
            ys = {F(math.floor(ec[1] * D), D), F(math.ceil(ec[1] * D), D)}
            cand = [(x, y) for x in xs for y in ys]
        else:
            da, db = ec2[0] - ec[0], ec2[1] - ec[1]
            if da != 0:
                xs = {F(math.floor(ec[0] * D), D), F(math.ceil(ec[0] * D), D)}
                cand = [(x, ec[1] + (x - ec[0]) * db / da) for x in xs]
            else:
                ys = {F(math.floor(ec[1] * D), D), F(math.ceil(ec[1] * D), D)}
                cand = [(ec[0], y) for y in ys]
        for p in sorted(cand, key=lambda p: max(p[0].denominator, p[1].denominator)):
            if domain(*p, kind=kind) and tops_at(G, p, sign) == T:
                return p
    return ec


def reps(G, tris, domain, sign):
    out = []
    for T in tris:
        Gs = [tuple(F(c) for c in g) for g in T]

        def hom(key, Gs=Gs):
            a, b1, b2 = key
            lin = [sign * F(a, 2) * g[2] + b1 * g[0] + b2 * g[1] for g in Gs]
            return (lin[1], lin[2], lin[0])

        def to_exp(p, Gs=Gs):
            u, v = p
            w = 1 - u - v
            h = [w * Gs[0][i] + u * Gs[1][i] + v * Gs[2][i] for i in range(3)]
            return None if h[2] == 0 else (h[0] / h[2], h[1] / h[2])
        rows = [Row(n, G[n].keys(), hom) for n in IF.ROWS]
        cells = refine(rows, [(F(0), F(0)), (F(1), F(0)), (F(0), F(1))])
        edges, verts = strata(cells)
        st = [("cell", (sum(p[0] for p in Q) / len(Q), sum(p[1] for p in Q) / len(Q)), None) for Q, _ in cells]
        for a, b in edges:
            c = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
            c2 = ((3 * a[0] + b[0]) / 4, (3 * a[1] + b[1]) / 4)
            st.append(("edge", c, c2))
        st += [("vertex", p, None) for p in verts]
        for kd, c, c2 in st:
            ec = to_exp(c)
            if ec is None or not domain(*ec, kind=kd):
                continue
            ec2 = to_exp(c2) if c2 is not None else None
            out.append(small_point(G, kd, ec, ec2, domain, sign))
    return out


def same(mine, theirs):
    return all(mine[n][0] == theirs[n][0] and sp.expand(mine[n][1] - theirs[n][1]) == 0 for n in IF.ROWS)


allok = True
U2tri = [[(F(1, 2), F(1, 2), 1), (1, 1, 0), (0, -1, 0)]]
Btri = [[(0, 1, 1), (-1, 0, 0), (0, -1, 0)], [(0, 1, 1), (0, -1, 0), (1, 1, 0)]]
A_fams = [  # name, M137 family, kwargs, triangles, domain, own builder (e1, e2) -> spec, M137 ev (e1, e2) -> list
    ("U", "U", {}, [[(0, 0, 1), (1, 0, 0), (0, 1, 0)], [(0, 0, 1), (1, 0, 0), (0, -1, 0)]],
     lambda a, b, kind: a > 0, lambda a, b: IF.fam_U(a, b), lambda a, b: [a, b]),
    ("U1", "U1", {}, [[(0, 1, 1), (1, 2, 0), (0, -1, 0)]], lambda a, b, kind: a > 0 and b < 1 + 2 * a,
     lambda a, b: IF.fam_U1(a, b), lambda a, b: [a, b]),
    ("U10", "U1", {"zero": True}, [[(0, 1, 1), (1, 2, 0), (0, -1, 0)]], lambda a, b, kind: a > 0 and b < 1 + 2 * a,
     lambda a, b: IF.fam_U1(a, None), lambda a, b: [a, 0]),
    ("B", "B", {}, Btri, lambda a, b, kind: b <= 1 if a <= 0 else b < 1 + a,
     lambda a, b: IF.fam_B(a, b), lambda a, b: [a, b]),
    ("B0", "B", {"zero": True}, Btri, lambda a, b, kind: b <= 1 if a <= 0 else b < 1 + a,
     lambda a, b: IF.fam_B(a, None), lambda a, b: [a, 0]),
]
for barred in (True, False):
    s = "b" if barred else "u"
    A_fams += [
        (f"U2{s}", "U2", {"barred": barred}, U2tri, lambda a, b, kind: a > F(1, 2) and b < a,
         lambda a, b, br=barred: IF.fam_U1(a, None, t=b, barred=br), lambda a, b: [a, b]),
        (f"U2{s}0", "U2", {"barred": barred, "zero": True}, U2tri, lambda a, b, kind: a > F(1, 2) and b < a,
         lambda a, b, br=barred: IF.fam_U1(a, None, t=None, barred=br, zero=True), lambda a, b: [a, 0]),
        (f"B2{s}", "B2", {"barred": barred}, U2tri, lambda a, b, kind: a > F(1, 2) and b < a,
         lambda a, b, br=barred: IF.fam_B(a, None, t=b, barred=br), lambda a, b: [a, b]),
        (f"B2{s}0", "B2", {"barred": barred, "zero": True}, U2tri, lambda a, b, kind: a > F(1, 2) and b < a,
         lambda a, b, br=barred: IF.fam_B(a, None, t=None, barred=br, zero=True), lambda a, b: [a, 0]),
    ]
tot = 0
for name, fam, kw, tris, domain, ownb, ev in A_fams:
    eng, G = IR.m137_groups(fam, **kw)
    pts = reps(G, tris, domain, 1)
    print(f"   {name}: points {[(str(a), str(b)) for a, b in pts]}", flush=True)
    bad = []
    for a, b in pts:
        _, mine = IR.own(ownb(a, b))
        theirs = IR.m137_faces(fam, ev(a, b), **kw)
        if not same(mine, theirs):
            bad.append((a, b))
    tot += len(pts)
    allok &= not bad
    print(f"(A) {name}: {len(pts)} strata sampled; mismatches {bad} [{time.time() - t0:.0f}s]", flush=True)

C_fams = [  # name, kind, kwargs, triangles, domain, (e1, e2) passed to own_point / m137_faces
    ("CU", "CU", {}, [[(1, 0, 1), (1, 0, 0), (0, 1, 0)], [(1, 0, 1), (1, 0, 0), (0, -1, 0)]],
     lambda a, b, kind: a > 1, lambda a, b: (a, b)),
    ("CU1", "CU1", {}, [[(1, 1, 1), (1, 2, 0), (0, -1, 0)]], lambda a, b, kind: a > 1 and b < 2 * a - 1,
     lambda a, b: (a, b)),
    ("CU10", "CU1", {"zero": True}, [[(1, 1, 1), (1, 2, 0), (0, -1, 0)]], lambda a, b, kind: a > 1 and b < 2 * a - 1,
     lambda a, b: (a, None)),
    ("CB", "CB", {}, [[(1, 1, 1), (1, 1, 0), (0, -1, 0)]], lambda a, b, kind: a > 1 and b <= a, lambda a, b: (a, b)),
    ("CB0", "CB", {"zero": True}, [[(1, 1, 1), (1, 1, 0), (0, -1, 0)]], lambda a, b, kind: a > 1 and b <= a,
     lambda a, b: (a, None)),
]
for barred in (True, False):
    s = "b" if barred else "u"
    for g0 in (False, True):
        C_fams += [
            (f"CU2{s}{' omG=0' if g0 else ''}", "CU2", {"barred": barred, "omG0": g0},
             [[(1, 1, 1), (1, 1, 0), (0, -1, 0)]], lambda a, b, kind: a > 1 and b < a, lambda a, b: (a, b)),
            (f"CU2{s}0{' omG=0' if g0 else ''}", "CU2", {"barred": barred, "zero": True, "omG0": g0},
             [[(1, 1, 1), (1, 1, 0), (0, -1, 0)]], lambda a, b, kind: a > 1 and b < a, lambda a, b: (a, None))]
    C_fams += [
        (f"CB3{s}", "CB3", {"barred": barred}, [[(1, 0, 1), (1, 1, 1), (1, 0, 0)]],
         lambda a, b, kind: a > 1 and 0 < b < 1, lambda a, b: (a, b)),
        (f"CB4{s}", "CB4", {"barred": barred}, [[(1, 1, 1), (1, 1, 0), (0, -1, 0)]],
         lambda a, b, kind: a > 1 and b < a, lambda a, b: (a, b)),
        (f"CB4{s}0", "CB4", {"barred": barred, "zero": True}, [[(1, 1, 1), (1, 1, 0), (0, -1, 0)]],
         lambda a, b, kind: a > 1 and b < a, lambda a, b: (a, None))]
for name, kind, kw, tris, domain, ev in C_fams:
    eng, G = RC.groups(kind, **kw)
    pts = reps(G, tris, domain, -1)
    print(f"   {name}: points {[(str(a), str(b)) for a, b in pts]}", flush=True)
    bad = []
    for a, b in pts:
        e1, e2 = ev(a, b)
        P, lim = IC.own_point(kind, e1, e2, **kw)
        mine = IC.own_faces(P, lim)
        theirs = IC.m137_faces(kind, e1, e2, **kw)
        if not same(mine, theirs):
            bad.append((a, b))
    tot += len(pts)
    allok &= not bad
    print(f"(C) {name}: {len(pts)} strata sampled; mismatches {bad} [{time.time() - t0:.0f}s]", flush=True)
print(f"ALL STRATA AGREE: {allok}; {tot} strata; total {time.time() - t0:.0f}s")
