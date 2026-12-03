"""M137 certificate for (B): X75's hF = 0 classification, parametric in (r, q), every stratum.

Setting (proof in b_proof.md).  Place over k = oo with hF = 0, x, l -> 0 (X73 alternative 1).  r > 0 is the decay
order of (x, l): x = k^-r xi, l = k^-r la with (xi, la) -> (X, L) != (0, 0).  z = k (Dx + x^2) is either == 0 or
z = k^q ze, ze -> Z != 0.  The slope equation gives z / k^(1-2r) -> V = X (X - r L), so q <= 1 - 2r, with
    q = 1 - 2r  <=>  V != 0, and then Z = V;       q < 1 - 2r or z == 0  =>  V = 0, L != 0 (so X in {0, rL}).
Engine: engine.py + bspec.py (Frenet section, r and q ring symbols, D xi from the slope equation, E^j la, E^j ze
symbolic).  Rows: C3, W11, P = W12 + W21, N = W12 - W21, H03, H04.

The (r, q) domain is mapped to a triangle (cells.py); the common top-group refinement is computed exactly and every
open cell, open edge and vertex with r > 0 at finite distance is examined.  On each stratum the face of a row is the
sum of its top groups read at the limits; it must vanish.  Exclusion is decided by exact Groebner bases over Q
(sympy) with the guards, then rational roots of the eliminants (Puiseux exponents are rational).

Stage 1: constants free, all r > 0.  Stage 2: r > 1/4, with the stage-1 solves hFF = hFFF = hFFFF = 0, lFF, mFFF
substituted in the ring (mFFG left free).

    swarm/sw run M137 swarm/M137/b_cert.py > swarm/M137/b_cert.txt
"""
import sys
import time
from fractions import Fraction as F
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bspec  # noqa: E402
from cells import Row, clip, refine, strata, area  # noqa: E402

t0 = time.time()
X, L, Z, r, q, inv = sp.symbols("X L Z r q inv")
o = sp.Symbol("omF")
ROWS = ["C3", "L4_W11", "P", "N", "L4_H03", "L5_H04"]


def hom(key):
    a, b, c = key
    return (-(b + 2 * c), -c, F(a, 2) + c)


def to_rq(p):
    u, v = p
    w = 1 - u - v
    if w == 0:
        return None
    rr = u / w
    return rr, 1 - 2 * rr - v / w


def to_uv(rr, qq):
    s = 1 - 2 * rr - qq
    if rr <= 0 or s < 0:
        return None
    w = 1 / (1 + rr + s)
    return rr * w, s * w


def Q(x):
    return sp.Rational(x.numerator, x.denominator)


def strip_nonzero(f, nonzero):
    """remove from f the irreducible factors that divide a guard"""
    if f == 0:
        return f
    c, fs = sp.factor_list(sp.expand(f))
    rest = sp.sympify(c)
    for b, e in fs:
        if b.free_symbols and any(sp.rem(sp.Poly(g, *sorted(g.free_symbols | b.free_symbols, key=str)),
                                         sp.Poly(b, *sorted(g.free_symbols | b.free_symbols, key=str))).is_zero
                                  for g in nonzero if g.free_symbols >= b.free_symbols and g != 0):
            continue
        rest *= b ** e
    return sp.expand(rest)


def rational_roots(g, var):
    P = sp.Poly(g, var)
    return sorted(set(rt for rt in sp.roots(P, filter="Q", multiple=True)))


PROFILE = set(sp.symbols("hF hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG"))


def presolve(eqs, guards):
    """Exact elimination of profile constants that occur linearly with a coefficient c * (monomial in guarded
    single symbols), c rational: such an equation only fixes that constant, so it is solved and substituted
    (numerators taken; the coefficient is nonzero by the guards).  Returns (remaining eqs, solved dict)."""
    gsyms = {g for g in guards if isinstance(g, sp.Symbol)}
    eqs = [sp.expand(e) for e in eqs if sp.expand(e) != 0]
    solved = {}
    changed = True
    while changed:
        changed = False
        for i, f in enumerate(eqs):
            for c in sorted(f.free_symbols & PROFILE, key=str):
                P = sp.Poly(f, c)
                if P.degree() != 1:
                    continue
                coef = P.coeff_monomial(c)
                cc, mon = sp.factor_terms(coef).as_coeff_Mul()
                if coef.free_symbols - gsyms or not (mon == 1 or all(
                        b in gsyms for b in sp.Mul.make_args(mon) for b in [b.as_base_exp()[0]])):
                    continue
                if cc == 0:
                    continue
                val = sp.expand(-(f - coef * c)) / coef
                solved[c] = val
                rest = []
                for j, g in enumerate(eqs):
                    if j == i:
                        continue
                    g2 = sp.expand(sp.numer(sp.together(g.subs(c, val))))
                    if g2 != 0:
                        rest.append(g2)
                eqs = rest
                changed = True
                break
            if changed:
                break
    return eqs, solved


def decide(eqs, guards, params, member, depth=0, label=""):
    """eqs, guards: sympy polys; params: tuple of free parameters (subset of (r, q)) ordered so that the last is
    eliminated last; member(dict) -> bool tests a rational parameter point.  Returns list of survivors (dicts)."""
    eqs, _ = presolve(eqs, guards)
    if any(not e.free_symbols for e in eqs):
        return []  # a nonzero constant
    eqs = [sp.expand(e) for e in eqs if sp.expand(e) != 0]
    gprod = sp.expand(sp.prod(guards)) if guards else sp.Integer(1)
    vars_ = sorted(set().union(*[e.free_symbols for e in eqs + [gprod]]) - set(params), key=str)
    gens = [inv] + vars_ + list(params)
    system = eqs + [sp.expand(inv * gprod - 1)]
    GB = sp.groebner(system, *gens, order="lex")
    if list(GB.exprs) == [1]:
        return []
    if not params:
        return [{"GB": [sp.factor(g) for g in GB.exprs]}]
    last = params[-1]
    Ip = [g for g in GB.exprs if g.free_symbols <= set(params)]
    if not Ip:
        return [{"family": tuple(str(p) for p in params), "GB": [sp.factor(g) for g in GB.exprs]}]
    uni = [g for g in GB.exprs if g.free_symbols <= {last}]
    if not uni:
        return [{"unresolved": [sp.factor(g) for g in Ip], "params": params}]
    out = []
    for rt in rational_roots(uni[0], last):
        if not member({last: rt}):  # partial membership: the slice at this value meets the stratum
            continue
        sub = {last: rt}
        rest = tuple(p for p in params if p != last)
        res = decide([e.subs(sub) for e in eqs], [g.subs(sub) for g in guards], rest,
                     (lambda d, sub=sub: member({**d, **sub})) if rest else member, depth + 1)
        for s_ in res:
            s_ = dict(s_)
            s_[last] = rt
            out.append(s_)
    return out


def face(E, G, syms, name, keys):
    return sp.expand(sum((E.to_sympy(G[name][k], drop_corr=True, syms=syms) for k in keys), sp.Integer(0)))


def strata_list(rows, poly):
    cells = refine(rows, poly)
    edges, verts = strata(cells)
    out = []
    for Qp, tops in cells:
        c = (sum(p[0] for p in Qp) / len(Qp), sum(p[1] for p in Qp) / len(Qp))
        out.append(("cell", Qp, c))
    for a, b in edges:
        out.append(("edge", (a, b), ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)))
    for p in verts:
        out.append(("vertex", p, p))
    return out


def inside_poly(Qp, p, strict=True):
    if p is None:
        return False
    n = len(Qp)
    for i in range(n):
        a, b = Qp[i], Qp[(i + 1) % n]
        cr = (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
        if cr < 0 or (strict and cr == 0):
            return False
    return True


def stratum_params(kind, geom):
    """(params, substitution, member) for a stratum."""
    if kind == "vertex":
        rr, qq = to_rq(geom)
        return (), {r: Q(rr), q: Q(qq)}, lambda d: True
    if kind == "cell":
        def member(d):
            if q not in d:  # only r fixed: does the line r = r0 (u - r0 w = 0) cross the open cell?
                r0 = F(int(sp.numer(d[r])), int(sp.denom(d[r])))
                vals = [p[0] - r0 * (1 - p[0] - p[1]) for p in geom]
                return min(vals) < 0 < max(vals)
            rr, qq = F(int(sp.numer(d[r])), int(sp.denom(d[r]))), F(int(sp.numer(d[q])), int(sp.denom(d[q])))
            return inside_poly(geom, to_uv(rr, qq))
        return (q, r), {}, member
    a, b = geom
    t = sp.Symbol("t")
    u = Q(a[0]) + t * Q(b[0] - a[0])
    v = Q(a[1]) + t * Q(b[1] - a[1])
    w = 1 - u - v
    rr = sp.cancel(u / w)
    qq = sp.cancel(1 - 2 * rr - v / w)

    def on_edge(rv, qv):
        p = to_uv(rv, qv)
        if p is None:
            return False
        cr = (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
        return cr == 0 and min(a, b) < p < max(a, b)
    if sp.diff(rr, t) != 0:
        tt = sp.solve(sp.Eq(r, rr), t)[0]
        qr = sp.cancel(qq.subs(t, tt))

        def member(d):
            rv = F(int(sp.numer(d[r])), int(sp.denom(d[r])))
            qv = qr.subs(r, d[r])
            return on_edge(rv, F(int(sp.numer(qv)), int(sp.denom(qv))))
        return (r,), {q: qr}, member
    rconst = sp.nsimplify(rr)

    def member(d):
        rv = F(int(sp.numer(rconst)), int(sp.denom(rconst)))
        return on_edge(rv, F(int(sp.numer(d[q])), int(sp.denom(d[q]))))
    return (q,), {r: rconst}, member


def describe(kind, geom):
    if kind == "vertex":
        return f"vertex (r,q)={tuple(str(x) for x in to_rq(geom))}"
    pts = geom if kind == "edge" else geom
    fin = [to_rq(p) for p in pts]
    return f"{kind} " + ", ".join("inf" if p is None else f"({p[0]},{p[1]})" for p in fin)


hFF, hFFF, hFFFF, lFF, mFFF, mFFG, lFG, omG = sp.symbols("hFF hFFF hFFFF lFF mFFF mFFG lFG omG")
EXPECT = {"C3": -hFF, "L4_W11": 4 * (lFF + o ** 2 - 6 * o + 12),
          "P": 12 * lFF * o + 3 * lFF + 4 * mFFF + 4 * o ** 3 + 3 * o ** 2 - 90 * o + 228,
          "L4_H03": -(9 * hFF + 2 * hFFF) / 12, "L5_H04": -(75 * hFF + 36 * hFFF + 4 * hFFFF) / 96}
EXPECT_N = 4 * (lFF * omG + 4 * lFG * o - 10 * lFG + mFFG + 3 * o ** 2 * omG - 14 * o * omG + 18 * omG)
CHECKED = []


def check_stage1_tops(E, G, syms, tops, rc):
    """On a stratum sent to stage 2: the tops of C3, W11, P, H03, H04 are single groups equal, corrections
    included, to the constant forms solved in stage 2 (so after the solves they vanish identically); for r > 1/3
    also N's top is the single group EXPECT_N (it fixes mFFG)."""
    for n, f in EXPECT.items():
        assert len(tops[n]) == 1, (n, tops[n])
        full = E.to_sympy(G[n][tops[n][0]], drop_corr=False, syms=syms)
        assert sp.expand(full - f) == 0, (n, full)
    if rc > F(1, 3):
        assert len(tops["N"]) == 1
        full = E.to_sympy(G["N"][tops["N"][0]], drop_corr=False, syms=syms)
        assert sp.expand(full - EXPECT_N) == 0, ("N", full)
    CHECKED.append(rc)


def analyse_stage(stage2):
    bspec.KEEP.clear()
    bspec.KEEP.add("mFFG")
    E = bspec.make(stage2=stage2)
    S = E.all_rows(want=["C3", "L4_W11", "L5_W12", "L5_W21", "L4_H03", "L5_H04"], contractions=False)
    syms = {n: sp.Symbol(n) for n in E.names}
    syms.update(xi=X, la=L, ze=Z, r=r, q=q)
    G = {n: E.groups(S[n]) for n in ROWS}
    rows = [Row(n, G[n].keys(), hom) for n in ROWS]
    tri = [(F(0), F(0)), (F(1), F(0)), (F(0), F(1))]
    rmin = F(0)
    if stage2:
        rmin = F(1, 4)
        tri = clip(tri, (F(4), F(0), F(-1)))  # 4u - w >= 0  <=>  r >= 1/4
    print(f"stage {'2' if stage2 else '1'}: rows evaluated {time.time() - t0:.1f}s; groups",
          {n: len(G[n]) for n in ROWS}, flush=True)
    return E, G, rows, syms, tri, rmin


def main():
    summary = []
    for stage2 in (False, True):
        E, G, rows, syms, tri, rmin = analyse_stage(stage2)
        st = strata_list(rows, tri)
        print(f"  {len(st)} strata in the clipped triangle", flush=True)
        for kind, geom, c in st:
            u, v = c
            w = 1 - u - v
            if w <= 0 or u <= 0 or u / w <= rmin:
                continue
            rc = u / w
            line = (v == 0)
            params, psub, member = stratum_params(kind, geom)
            tops = {R.name: tuple(sorted(R.tops(c))) for R in rows}
            faces = {n: face(E, G, syms, n, tops[n]) for n in ROWS}
            corr = {n: any(E.has_corr(G[n][k]) for k in tops[n]) for n in ROWS}
            desc = describe(kind, geom) + (" [LINE q=1-2r]" if line else " [interior]")
            if not stage2 and kind == "vertex" and to_rq(geom) == (F(1, 4), F(1, 2)):
                print(f"== {desc}: the corner r = 1/4, q = 1/2 (excluded elsewhere, ACCEPTED)", flush=True)
                for n in ROWS:  # faces only, with Z = V = X (X - L/4); not decided here
                    fz = sp.factor(sp.expand(faces[n].subs(psub).subs(Z, X * (X - L / 4))))
                    print(f"   face {n}: {fz}   (corrections in the top groups: {corr[n]})", flush=True)
                summary.append((1, desc, "corner"))
                continue
            pts = [geom] if kind == "vertex" else list(geom)
            right = all(4 * p[0] - (1 - p[0] - p[1]) > 0 for p in pts) if kind == "vertex" else \
                all(4 * p[0] - (1 - p[0] - p[1]) >= 0 for p in pts) and 4 * u - w > 0
            if line:
                branches = [("Z=V", {Z: X * (X - r * L)}, [X, X - r * L])]
            else:
                branches = [("X=0", {X: 0}, [L, Z]), ("X=rL", {X: r * L}, [L, Z])]
            verdicts = []
            for bname, bsub, guards in branches:
                gs = [sp.expand(g.subs(psub)) for g in guards]
                eqs = []
                for n in ROWS:
                    f = sp.expand(faces[n].subs(bsub).subs(psub))
                    f = strip_nonzero(f, gs)
                    eqs.append((n, f))
                txt = " | ".join(f"{n}: {sp.factor(f)}" for n, f in eqs)
                # try small row sets first (any subset of the necessary conditions suffices)
                res = None
                allres = {}
                for subset in (("N",), ("C3", "L4_H03"), ("C3", "L4_H03", "L5_H04"), ("L4_W11", "P"),
                               ("L4_W11", "P", "N"), ("C3", "L4_W11", "P", "N")):
                    sel = [f for n, f in eqs if n in subset]
                    res = decide(sel, gs, params, member)
                    allres[subset] = res
                    if res == []:
                        verdicts.append(f"{bname}: EXCLUDED by {'+'.join(subset)}")
                        break
                else:
                    res = allres[("C3", "L4_H03", "L5_H04")]
                    if not stage2 and right:
                        check_stage1_tops(E, G, syms, tops, rc)
                    kept = "stage 2" if (not stage2 and right) else "SURVIVES"
                    verdicts.append(f"{bname}: {kept} {res if stage2 else ''}")
                print(f"== {desc}\n   {bname}: {txt}", flush=True)
            print("   verdict: " + "; ".join(verdicts), flush=True)
            summary.append((2 if stage2 else 1, desc, "; ".join(verdicts)))
    print(f"\nstage-1 tops on the {len(CHECKED)} stage-2 strata checked exactly (groups incl. corrections)")
    print("\nSUMMARY")
    for s_ in summary:
        print(f"  stage {s_[0]}: {s_[1]}: {s_[2]}")
    print(f"total {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
