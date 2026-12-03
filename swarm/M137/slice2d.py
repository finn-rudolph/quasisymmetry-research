"""Generic two-exponent face analysis (used for (A)); the same method as b_cert.py.

A family is an Engine whose two monomial symbols carry the exponents e1, e2 (ring symbols), a domain given as a
list of triangles in homogeneous coordinates (each vertex (E1, E2, W): W = 1 a finite point, W = 0 a direction),
a predicate classifying exact rational points (in the domain? which constraint branch?), and the rows.
Every open cell, open edge and vertex of the common top-group refinement inside each triangle is examined; strata
at infinity (W = 0) are not places.  Faces must vanish at the limits; decide() (b_cert.py) settles each branch.
"""
from fractions import Fraction as F

import sympy as sp

from b_cert import decide, strip_nonzero
from cells import Row, refine, strata


def solve3(Mt, v):
    """solve M lam = v, M 3x3 given as columns (exact)"""
    M = sp.Matrix([[sp.Rational(Mt[j][i]) for j in range(3)] for i in range(3)])
    s = M.LUsolve(sp.Matrix([sp.Rational(x) for x in v]))
    return [F(int(sp.numer(x)), int(sp.denom(x))) for x in s]


class Family:
    sign_a = 1  # -1: dominance by the largest order in rho = 1/k (places over k = 0)

    def __init__(self, name, E, rows, S, e1, e2, syms, triangles, branches, subsets, domain):
        """branches(point_info) -> list of (bname, subs, guards); point_info has 'e' (sympy params subs),
        'kind'; domain(e1v, e2v) -> True if the exact rational exponent point is a place of the family."""
        self.name, self.E, self.rows, self.S = name, E, rows, S
        self.e1, self.e2, self.syms = e1, e2, syms
        self.triangles, self.branches, self.subsets, self.domain = triangles, branches, subsets, domain
        self.G = {n: E.groups(S[n]) for n in rows}

    def run(self, log=print, summary=None):
        out = []
        for ti, T in enumerate(self.triangles):
            Gs = [tuple(F(c) for c in g) for g in T]

            def hom(key, Gs=Gs):
                a, b1, b2 = key
                lin = [self.sign_a * F(a, 2) * g[2] + b1 * g[0] + b2 * g[1] for g in Gs]  # at each generator
                # point (u, v) = lam1 G1 + lam2 G2 + (1 - lam1 - lam2) G0
                return (lin[1], lin[2], lin[0])

            def to_exp(p, Gs=Gs):
                u, v = p
                w = 1 - u - v
                h = [w * Gs[0][i] + u * Gs[1][i] + v * Gs[2][i] for i in range(3)]
                if h[2] == 0:
                    return None
                return (h[0] / h[2], h[1] / h[2])

            def to_uv(e1v, e2v, Gs=Gs):
                lam = solve3(Gs, (e1v, e2v, 1))
                s = sum(lam)
                if s <= 0:
                    return None
                lam = [x / s for x in lam]
                if min(lam) < 0:
                    return None
                return (lam[1], lam[2])

            rows = [Row(n, self.G[n].keys(), hom) for n in self.rows]
            tri = [(F(0), F(0)), (F(1), F(0)), (F(0), F(1))]
            cells = refine(rows, tri)
            edges, verts = strata(cells)
            st = [("cell", Q, (sum(p[0] for p in Q) / len(Q), sum(p[1] for p in Q) / len(Q))) for Q, _ in cells]
            st += [("edge", (a, b), ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)) for a, b in edges]
            st += [("vertex", p, p) for p in verts]
            log(f"[{self.name}] triangle {ti}: {len(cells)} cells, {len(edges)} edges, {len(verts)} vertices")
            for kind, geom, c in st:
                ec = to_exp(c)
                if ec is None or not self.domain(*ec, kind=kind):
                    continue
                params, psub, member, desc = self.param(kind, geom, to_exp, to_uv, Gs)
                tops = {R.name: tuple(sorted(R.tops(c))) for R in rows}
                faces = {n: sp.expand(sum((self.E.to_sympy(self.G[n][k], drop_corr=True, syms=self.syms)
                                           for k in tops[n]), sp.Integer(0))) for n in self.rows}
                info = {"kind": kind, "rep": ec, "psub": psub, "params": params}
                verdicts = []
                lines = []
                for bname, bsub, guards in self.branches(info):
                    gs = [sp.expand(sp.sympify(g).subs(psub)) for g in guards]
                    eqs = {}
                    for n in self.rows:
                        f = sp.expand(sp.numer(sp.together(faces[n].subs(bsub).subs(psub))))
                        eqs[n] = strip_nonzero(f, gs) if f != 0 else f
                    lines.append(f"   {bname}: " + " | ".join(f"{n}: {sp.factor(f)}" for n, f in eqs.items()))
                    if len(lines) == 1:
                        log(f"== {desc}")
                    log(lines[-1])
                    res = None
                    for subset in self.subsets:
                        res = decide([eqs[n] for n in subset], gs, params, member)
                        if res == []:
                            verdicts.append(f"{bname}: EXCLUDED by {'+'.join(subset)}")
                            break
                    else:
                        verdicts.append(f"{bname}: SURVIVES {res}")
                log("   verdict: " + "; ".join(verdicts))
                out.append((desc, verdicts))
        return out

    def param(self, kind, geom, to_exp, to_uv, Gs):
        e1, e2 = self.e1, self.e2
        Qr = lambda x: sp.Rational(x.numerator, x.denominator)  # noqa: E731
        if kind == "vertex":
            ev = to_exp(geom)
            return (), {e1: Qr(ev[0]), e2: Qr(ev[1])}, (lambda d: True), f"vertex ({e1},{e2})=({ev[0]},{ev[1]})"
        if kind == "cell":
            from b_cert import inside_poly

            def member(d):
                if e2 not in d:  # only e1 fixed: does the line e1 = c cross the open cell?
                    c = F(str(d[e1]))
                    vals = []
                    for p in geom:
                        u, v = p
                        w = 1 - u - v
                        h = [w * Gs[0][i] + u * Gs[1][i] + v * Gs[2][i] for i in range(3)]
                        vals.append(c * h[2] - h[0])
                    return min(vals) < 0 < max(vals)
                p = to_uv(F(str(d[e1])), F(str(d[e2])))
                return p is not None and inside_poly(geom, p)
            pts = sorted(set(str(to_exp(p)) for p in geom))
            return (e2, e1), {}, member, f"cell {pts}"
        a, b = geom
        ea, eb = to_exp(a), to_exp(b)
        t = sp.Symbol("t")
        # homogeneous parametrization of the edge
        u = sp.Rational(a[0]) + t * sp.Rational(b[0] - a[0])
        v = sp.Rational(a[1]) + t * sp.Rational(b[1] - a[1])
        # recover exponents along the edge via to_exp at symbolic t: do it with the generators
        pts = [to_exp(a), to_exp(b)]
        desc = f"edge {pts[0]} -> {pts[1]}"
        # two points (or one point and a direction) define the line; take two finite points on the edge
        p1 = to_exp(((a[0] * 2 + b[0]) / 3, (a[1] * 2 + b[1]) / 3))
        p2 = to_exp(((a[0] + b[0] * 2) / 3, (a[1] + b[1] * 2) / 3))

        def on_edge(e1v, e2v):
            p = to_uv(e1v, e2v)
            if p is None:
                return False
            cr = (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
            return cr == 0 and min(a, b) < p < max(a, b)
        if p1[0] != p2[0]:
            slope = (p2[1] - p1[1]) / (p2[0] - p1[0])
            e2_of = Qr(p1[1]) + Qr(slope) * (e1 - Qr(p1[0]))

            def member(d):
                ev = F(str(d[e1]))
                return on_edge(ev, p1[1] + slope * (ev - p1[0]))
            return (e1,), {e2: e2_of}, member, desc + f": {e2} = {sp.expand(e2_of)}"
        e1c = Qr(p1[0])

        def member(d):
            return on_edge(p1[0], F(str(d[e2])))
        return (e2,), {e1: e1c}, member, desc + f": {e1} = {e1c}"
