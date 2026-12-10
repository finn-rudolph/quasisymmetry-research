"""Referee's own exhaustive fan for X116 over the exponent plane (b, q), from review/indep_groups.json.

No lane code and no lane certificate is used.  Method:
1. For each row, every pair of keys whose tie can be at the top somewhere in the closed domain gives a line
   (exact interval test along the line).  These lines and the domain boundaries form an arrangement; on each of
   its relatively open cells (vertices, open edges/rays, open 2-cells) the top set of every row is constant.
2. All cells are enumerated exactly (vertices = pairwise intersections; edges between consecutive vertices;
   2-cells by exact epsilon offsets from edge midpoints, deduplicated by sign vector).
3. On each cell inside the domain the faces (sum of the coefficients of the top keys, with the cell's affine
   equalities substituted) are reduced: Groebner basis with the saturation 1 - w*L*dl*(P), eliminating everything
   but b, q.  P != 0 is used only where q > 0 in chart Z (pole of z) and always in charts C, D.
4. Affine factors of the elimination polynomials are added as lines and the arrangement is recomputed until
   their signs are constant on every cell; a cell is excluded when an elimination polynomial has a nonzero
   constant, or a product of affine factors of constant nonzero sign, on it.
Survivors are printed with their reduced basis.
Usage: own_fan.py [rows]   e.g. own_fan.py F,G  (default: all rows S,F,G)
"""
from fractions import Fraction as Fr
from itertools import combinations
import json
import sys
import time
from math import gcd
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
b, q, X, L, P, w = sp.symbols("b q X L P w")
CONST = "dl hF hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG".split()
CS = sp.symbols(CONST)
LOC = {str(s): s for s in (b, q, X, L, P) + tuple(CS)}
dl = CS[0]
T0 = time.time()
NO_DL = bool(__import__("os").environ.get("NO_DL"))  # drop the guard dl != 0 from the saturation


def norm_line(a, bb, c):
    a, bb, c = (Fr(v) for v in (a, bb, c))
    den = 1
    for v in (a, bb, c):
        den = den * v.denominator // gcd(den, v.denominator)
    a, bb, c = (int(v * den) for v in (a, bb, c))
    g = gcd(gcd(abs(a), abs(bb)), abs(c)) or 1
    a, bb, c = a // g, bb // g, c // g
    if a < 0 or (a == 0 and bb < 0):
        a, bb, c = -a, -bb, -c
    return (a, bb, c)


def domain(chart):
    # list of (form, strict) meaning form(b,q) > 0 or >= 0
    if chart == "Z":
        return [((1, 0, 0), True), ((0, 1, 0), False)]
    return [((1, 0, 0), True), ((1, -1, 0), True)]


def ev(form, pt):
    return form[0] * pt[0] + form[1] * pt[1] + form[2]


def in_domain(chart, pt):
    return all((ev(f, pt) > 0) if s else (ev(f, pt) >= 0) for f, s in domain(chart))


def line_point_dir(ln):
    a, bb, c = ln
    if bb != 0:
        p0 = (Fr(0), Fr(-c, bb))
    else:
        p0 = (Fr(-c, a), Fr(0))
    return p0, (Fr(-bb), Fr(a))


def relevant_lines(keys, chart):
    out = set()
    for k1, k2 in combinations(keys, 2):
        d = (k1[0] - k2[0], k1[1] - k2[1], k1[2] - k2[2])
        if d[0] == 0 and d[1] == 0:
            continue
        ln = norm_line(*d)
        if ln in out:
            continue
        p0, dr = line_point_dir(ln)
        lo, hi = None, None
        ok = True
        cons = [(tuple(Fr(x) for x in f), False) for f, _ in domain(chart)]  # closed domain
        cons += [((Fr(k1[0] - k[0]), Fr(k1[1] - k[1]), Fr(k1[2] - k[2])), False) for k in keys]
        for f, _ in cons:  # f(p0 + s dr) >= 0
            c0 = ev(f, p0)
            c1 = f[0] * dr[0] + f[1] * dr[1]
            if c1 == 0:
                if c0 < 0:
                    ok = False
                    break
            elif c1 > 0:
                s = -c0 / c1
                lo = s if lo is None else max(lo, s)
            else:
                s = -c0 / c1
                hi = s if hi is None else min(hi, s)
        if ok and (lo is None or hi is None or lo <= hi):
            out.add(ln)
    return out


def intersect(l1, l2):
    a1, b1, c1 = l1
    a2, b2, c2 = l2
    det = a1 * b2 - a2 * b1
    if det == 0:
        return None
    return (Fr(-c1 * b2 + c2 * b1, det), Fr(-a1 * c2 + a2 * c1, det))


def cells(lines):
    lines = sorted(lines)
    on = {ln: [] for ln in lines}
    verts = set()
    for l1, l2 in combinations(lines, 2):
        p = intersect(l1, l2)
        if p is not None:
            verts.add(p)
            on[l1].append(p)
            on[l2].append(p)
    out = [("v", p, None) for p in verts]
    edge_pts = []
    for ln in lines:
        p0, dr = line_point_dir(ln)
        par = sorted(set(((p[0] - p0[0]) * dr[0] + (p[1] - p0[1]) * dr[1]) / (dr[0] ** 2 + dr[1] ** 2)
                         for p in on[ln]))
        if not par:
            reps = [Fr(0)]
        else:
            reps = [par[0] - 1] + [(x + y) / 2 for x, y in zip(par, par[1:])] + [par[-1] + 1]
        for s in reps:
            pt = (p0[0] + s * dr[0], p0[1] + s * dr[1])
            out.append(("e", pt, ln))
            edge_pts.append((pt, ln))
    seen = set()
    for pt, ln in edge_pts:
        nv = (Fr(ln[0]), Fr(ln[1]))
        eps = Fr(1)
        for o in lines:
            if o == ln:
                continue
            v = ev(o, pt)
            sl = o[0] * nv[0] + o[1] * nv[1]
            assert v != 0
            if sl != 0:
                eps = min(eps, abs(v / sl) / 2)
        for sg in (1, -1):
            p2 = (pt[0] + sg * eps * nv[0], pt[1] + sg * eps * nv[1])
            sig = tuple((ev(o, p2) > 0) - (ev(o, p2) < 0) for o in lines)
            assert 0 not in sig
            if sig not in seen:
                seen.add(sig)
                out.append(("f", p2, None))
    return out


def top(keys, pt):
    vals = {k: k[0] * pt[0] + k[1] * pt[1] + k[2] for k in keys}
    m = max(vals.values())
    return tuple(sorted(k for k, v in vals.items() if v == m))


def hull_subs(kind, pt, ln):
    if kind == "v":
        return {b: sp.Rational(pt[0].numerator, pt[0].denominator), q: sp.Rational(pt[1].numerator, pt[1].denominator)}
    if kind == "e":
        a, bb, c = ln
        if bb != 0:
            return {q: sp.Rational(-a, bb) * b + sp.Rational(-c, bb)}
        return {b: sp.Rational(-c, a)}
    return {}


def decide(chart, kind, pt, ln, faces):
    """Return (status, info).  status: 'excluded' or 'survives'."""
    eqs = [sp.expand(f) for f in faces if sp.expand(f) != 0]
    if not eqs:
        return "survives", "no nonzero face"
    q_pos = (chart != "Z") or (pt[1] > 0)
    sat = w * L * (1 if NO_DL else dl) * (P if q_pos else 1) - 1
    gens_free = sorted(set().union(*[e.free_symbols for e in eqs]) - {b, q}, key=str)
    if P not in gens_free and q_pos:
        gens_free.append(P)
    elim = [w] + [g for g in gens_free]
    params = [s for s in (b, q) if any(s in e.free_symbols for e in eqs)]
    G = sp.groebner(eqs + [sat], *(elim + params), order="lex")
    if list(G.exprs) == [1]:
        return "excluded", "unit"
    elim_polys = [g for g in G.exprs if not (g.free_symbols & set(elim))]
    return "check", (G, elim_polys)


def affine_factors(poly):
    out = []
    for f, _ in sp.factor_list(poly)[1]:
        pol = sp.Poly(f, b, q)
        if pol.total_degree() == 1:
            out.append(norm_line(*(Fr(str(pol.coeff_monomial(m))) for m in (b, q, 1))))
        elif pol.total_degree() > 1:
            out.append(("nonaffine", f))
    return out


def sign_at(f, pt, subs):
    val = f.subs({b: sp.Rational(pt[0].numerator, pt[0].denominator), q: sp.Rational(pt[1].numerator, pt[1].denominator)})
    return sp.sign(val)


def run(chart, rows, data):
    keys = {r: [tuple(k) for k, _ in data[chart][r]] for r in rows}
    coef = {r: {tuple(k): sp.sympify(v, locals=LOC) for k, v in data[chart][r]} for r in rows}
    lines = set()
    for r in rows:
        lines |= relevant_lines(keys[r], chart)
    base = {norm_line(*f) for f, _ in domain(chart)}
    lines |= base
    extra = set()
    for it in range(6):
        cl = cells(lines | extra)
        cl = [c for c in cl if in_domain(chart, c[1])]
        new = set()
        results = []
        cache = {}
        for kind, pt, ln in cl:
            tops = tuple(top(keys[r], pt) for r in rows)
            hs = hull_subs(kind, pt, ln)
            faces = [sp.expand(sum(coef[r][k] for k in tp).subs(hs, simultaneous=True)) for r, tp in zip(rows, tops)]
            ck = (tuple(faces), kind == "v" and pt or None, chart != "Z" or pt[1] > 0)
            if ck not in cache:
                cache[ck] = decide(chart, kind, pt, ln, faces)
            st, info = cache[ck]
            if st == "check":
                G, ep = info
                # excluded if some elimination polynomial is nonzero at every point of the cell
                done = False
                for g in ep:
                    gg = sp.expand(g.subs(hs, simultaneous=True))
                    if gg.free_symbols == set():
                        if gg != 0:
                            done = True
                            break
                        continue
                    fac = affine_factors(gg)
                    if any(isinstance(f, tuple) and f and f[0] == "nonaffine" for f in fac):
                        continue
                    for f in fac:
                        if f not in lines | extra and not (kind == "e" and f == ln):
                            new.add(f)
                    if all(ev(f, pt) != 0 for f in fac):
                        done = True
                        break
                st = "excluded" if done else "survives"
                info = G
            results.append((kind, pt, ln, tops, faces, st, info))
        if not new:
            break
        extra |= new
    return results, lines | extra


def main():
    rows_arg = sys.argv[1].split(",") if len(sys.argv) > 1 else None
    data = json.loads((HERE / "indep_groups.json").read_text())
    for chart in "ZCD":
        rows = rows_arg or sorted(data[chart])
        rows = [r for r in rows if r in data[chart]]
        res, lines = run(chart, rows, data)
        n = {k: sum(1 for r in res if r[0] == k) for k in "vef"}
        exc = sum(1 for r in res if r[5] == "excluded")
        print(f"chart {chart}, rows {rows}: {len(lines)} lines, cells v/e/f = {n['v']}/{n['e']}/{n['f']}, "
              f"excluded {exc}, surviving {len(res) - exc}  ({time.time() - T0:.1f}s)")
        for kind, pt, ln, tops, faces, st, info in res:
            if st != "excluded":
                if kind == "v":
                    where = f"vertex (b,q)=({pt[0]},{pt[1]})"
                elif kind == "e":
                    where = f"edge on {ln[0]}b+{ln[1]}q+{ln[2]}=0 through ({pt[0]},{pt[1]})"
                else:
                    where = f"2-cell at ({pt[0]},{pt[1]})"
                gb = [sp.factor(g) for g in info.exprs] if hasattr(info, "exprs") else info
                print(f"   SURVIVES {where}: faces {[sp.factor(f) for f in faces]}; reduced basis {gb}")
    print(f"total {time.time() - T0:.1f}s")


if __name__ == "__main__":
    main()
