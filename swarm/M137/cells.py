"""Exact common refinement of the top-group (tropical) subdivisions of several rows, in two exponents.

A group key (a, b1, b2) of the engine has k-order a/2 + b1 e1 + b2 e2, with (e1, e2) affine in the cell coordinates.
The exponent domain is mapped to a closed triangle by homogeneous coordinates (u, v, w), u + v + w = 1, so that each
order comparison is a *linear* form in (u, v, w): dominance on a polygon is then checked at its vertices (which
include the points at infinity, w = 0).  The caller supplies hom(key) -> (cu, cv, cw) with
    order(key) * w = cu u + cv v + cw w.
Points with w = 0 are at infinity and are not places; strata are reported only where w > 0.
"""
from fractions import Fraction as F


def clip(poly, h):
    """poly: list of (u, v) (convex, ccw); h = (cu, cv, cw): keep cu u + cv v + cw (1-u-v) >= 0."""
    cu, cv, cw = h
    f = lambda p: cu * p[0] + cv * p[1] + cw * (1 - p[0] - p[1])
    out = []
    n = len(poly)
    for i in range(n):
        p, q = poly[i], poly[(i + 1) % n]
        fp, fq = f(p), f(q)
        if fp >= 0:
            out.append(p)
        if (fp > 0 and fq < 0) or (fp < 0 and fq > 0):
            t = fp / (fp - fq)
            out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    # dedupe consecutive duplicates
    res = []
    for p in out:
        if not res or res[-1] != p:
            res.append(p)
    if len(res) > 1 and res[0] == res[-1]:
        res.pop()
    return res


def area(poly):
    s = F(0)
    n = len(poly)
    for i in range(n):
        s += poly[i][0] * poly[(i + 1) % n][1] - poly[(i + 1) % n][0] * poly[i][1]
    return s / 2


def centroid(poly):
    n = len(poly)
    return (sum(p[0] for p in poly) / n, sum(p[1] for p in poly) / n)


def val(h, p):
    return h[0] * p[0] + h[1] * p[1] + h[2] * (1 - p[0] - p[1])


def diff(h, g):
    return (h[0] - g[0], h[1] - g[1], h[2] - g[2])


class Row:
    def __init__(self, name, keys, hom):
        self.name = name
        self.keys = list(keys)
        self.h = {k: hom(k) for k in self.keys}

    def tops(self, p):
        vals = {k: val(self.h[k], p) for k in self.keys}
        m = max(vals.values())
        return [k for k, v in vals.items() if v == m]


def refine(rows, poly):
    """Partition poly into convex cells on each of which every row has a single top group."""
    cells = []
    stack = [poly]
    while stack:
        P = stack.pop()
        if len(P) < 3 or area(P) == 0:
            continue
        c = centroid(P)
        tops = {}
        halfs = []
        for R in rows:
            ts = R.tops(c)
            g = ts[0]
            if len(ts) > 1:  # tie at the centroid: pick the group that is top at a nearby perturbation
                eps = F(1, 10 ** 6)
                for dp in ((eps, eps / 3), (-eps / 3, eps), (eps / 7, -eps)):
                    pp = (c[0] + dp[0], c[1] + dp[1])
                    ts2 = R.tops(pp)
                    if len(ts2) == 1:
                        g = ts2[0]
                        break
            tops[R.name] = g
            for k in R.keys:
                if k != g:
                    halfs.append(diff(R.h[g], R.h[k]))
        Q = P
        used = []
        for h in halfs:
            vs = [val(h, p) for p in Q]
            if min(vs) >= 0:
                continue
            Q = clip(Q, h)
            used.append(h)
            if len(Q) < 3 or area(Q) == 0:
                break
        if len(Q) < 3 or area(Q) == 0:
            raise RuntimeError("degenerate region at centroid; refine tie handling")
        # verify: in Q every chosen top dominates (>=) at all vertices
        for R in rows:
            g = tops[R.name]
            for k in R.keys:
                assert all(val(diff(R.h[g], R.h[k]), p) >= 0 for p in Q), (R.name, g, k)
        cells.append((Q, tops))
        rest = P
        for h in used:
            neg = (-h[0], -h[1], -h[2])
            piece = clip(rest, neg)
            if len(piece) >= 3 and area(piece) != 0:
                stack.append(piece)
            rest = clip(rest, h)
            if len(rest) < 3 or area(rest) == 0:
                break
    return cells


def strata(cells):
    """Edges and vertices of the cell complex (exact)."""
    verts = set()
    edges = set()
    for Q, _ in cells:
        n = len(Q)
        for i in range(n):
            verts.add(Q[i])
            a, b = Q[i], Q[(i + 1) % n]
            edges.add((min(a, b), max(a, b)))
    # split edges at vertices lying on them (T-junctions)
    out = set()
    for a, b in edges:
        on = [p for p in verts if p not in (a, b) and _between(a, b, p)]
        pts = sorted([a, b] + on)
        for i in range(len(pts) - 1):
            out.add((pts[i], pts[i + 1]))
    return out, verts


def _between(a, b, p):
    cr = (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
    if cr != 0:
        return False
    return min(a, b) < p < max(a, b)
