"""M158: the curve fan at t = 0 (engine 1), staged by rows, every cell decided by Singular.

Usage: swarm/sw run M158 swarm/M158/fan/curve_fan.py STAGES [OUT.json]
  STAGES: rows per stage, ';'-separated, each ','-separated (the slope row 'S' is always in stage 1), e.g.
          "C3,L4_W11;W30,W31;H30,H40"
A cell of stage k is examined only if its parent (its cell for the rows of stages < k) survived.
Exponent space: POLE orders (m, d, w) of x, l, z in units of nu(T) (fanlib.py).  Charts:
  xz0: x, z not identically 0, m = 0 (x -> X != 0), plane (d, w)
  xzP: x, z not identically 0, m != 0; the slope row then needs a tie of two of its four groups at the top:
       planes AB (d = -m), AC (d = m), AE (w = m+d+2), BE (w = 2), CE (w = 2m+2) (BC is m = 0)
  x  : z == 0, plane (m, d)       z : x == 0, plane (d, w)
Every cell: the faces of all rows used so far, guards X L Z b h != 0 (as present), Groebner basis (unit?),
profile-free elimination, exponent elimination, rational roots inside the open cell.
"""
import json
import sys
import time
from fractions import Fraction as Fr

sys.path.insert(0, "swarm/M158/fan")
sys.path.insert(0, ".")
import fanlib as FL
from qslib import singular as SG

T0 = time.time()
G3 = {}
EXTRA = {"xz0": [(0, 1, 0, 0)]}      # plane name -> extra hull equations (c0, cm, cd, cw): c0 + cm m + cd d + cw w = 0
DOMAIN = {}                          # plane name -> extra strict inequalities (same format, > 0) for the root tests


def setup_engine1():
    names, raw = FL.load_rows()
    for chart in ("xz", "x", "z"):
        G3[chart] = {r: FL.groups_of(names, raw[r], chart) for r in FL.ROWS13}
        G3[chart]["S"] = FL.slope_groups(chart)
        G3[chart]["sgn_m"] = {(0, 1, 0, 0): FL.ONE, (0, 0, 0, 0): FL.ONE}   # pseudo-row: splits at m = 0
    print(f"groups built {time.time()-T0:.1f} s", flush=True)


# planes: name, chart, map params (s1, s2) -> (m, d, w) as affine 3x3 [const, s1, s2] per coordinate,
#         domain clips (pairs of slope-group keys (top, other): top >= other), drop cells with m == 0
A, B, C, E = (0, 1, 1, 0), (0, 0, 0, 0), (0, 2, 0, 0), (-2, 0, 0, 1)
PLANES = [
    ("xz0", "xz", ((0, 0, 0), (0, 1, 0), (0, 0, 1)), [], False, ("d", "w")),
    ("xzAB", "xz", ((0, 1, 0), (0, -1, 0), (0, 0, 1)), [(A, C), (A, E)], True, ("m", "w")),
    ("xzAC", "xz", ((0, 1, 0), (0, 1, 0), (0, 0, 1)), [(A, B), (A, E)], True, ("m", "w")),
    ("xzAE", "xz", ((0, 1, 0), (0, 0, 1), (2, 1, 1)), [(A, B), (A, C)], True, ("m", "d")),
    ("xzBE", "xz", ((0, 1, 0), (0, 0, 1), (2, 0, 0)), [(B, A), (B, C)], True, ("m", "d")),
    ("xzCE", "xz", ((0, 1, 0), (0, 0, 1), (2, 2, 0)), [(C, A), (C, B)], True, ("m", "d")),
    ("x", "x", ((0, 1, 0), (0, 0, 1), (0, 0, 0)), [], False, ("m", "d")),
    ("z", "z", ((0, 0, 0), (0, 1, 0), (0, 0, 1)), [], False, ("d", "w")),
]


def restrict(key, mp):
    """3D group key (c0, cm, cd, cw) -> affine triple in (s1, s2)"""
    c0, cm, cd, cw = key
    a = [Fr(c0), Fr(0), Fr(0)]
    for coef, row in zip((cm, cd, cw), mp):
        for i in range(3):
            a[i] += coef * row[i]
    return tuple(a)


def to3(mp, p):
    return tuple(Fr(r[0]) + r[1] * p[0] + r[2] * p[1] for r in mp)


def val3(key, y):
    return key[0] + key[1] * y[0] + key[2] * y[1] + key[3] * y[2]


def signature(rows, chart, y):
    sig = []
    for r in rows:
        gs = G3[chart][r]
        vals = {k: val3(k, y) for k in gs}
        mx = max(vals.values())
        sig.append((r, tuple(sorted(k for k, v in vals.items() if v == mx))))
    return tuple(sig)


def bound_box(rows, chart, mp):
    """a box containing every vertex of the arrangement of all tie lines (Cramer bound)"""
    amax, cmax = 1, 1
    for r in rows:
        fs = {restrict(k, mp) for k in G3[chart][r]}
        fs = list(fs)
        for f in fs:
            for g in fs:
                amax = max(amax, abs(f[1] - g[1]), abs(f[2] - g[2]))
                cmax = max(cmax, abs(f[0] - g[0]))
    # with rational data (planes of the quadrupole charts), scale to integers: a common denominator D of all the
    # coefficients; a vertex then has |coordinate| <= 2 (D amax)(D cmax), a line without vertices passes within
    # D cmax of the origin
    from math import lcm
    D = 1
    for r in rows:
        for k in G3[chart][r]:
            for c in restrict(k, mp):
                D = lcm(D, Fr(c).denominator)
    Bx = 4 * (D * amax) * (D * cmax) + 10
    return [(-Bx, -Bx), (Bx, -Bx), (Bx, Bx), (-Bx, Bx)]


TILING = {"planes": 0, "pieces": 0, "pairs": 0}


def check_tiling(rowfuncs, dom, polys):
    """exact: the pieces have positive area, pairwise disjoint interiors, total area = area(dom) (so their closures
    cover dom), and on each piece every row has one function that is >= every other at all vertices (so one top
    group per row on the whole closed piece, by convexity)"""
    tot = Fr(0)
    for P in polys:
        a = FL.area(P)
        assert a > 0, "piece with nonpositive area"
        tot += a
        c = FL.centroid(P)
        for fs in rowfuncs:
            vals = [FL.lin(f, c) for f in fs]
            mx = max(vals)
            cands = [g for g, v in zip(fs, vals) if v == mx]     # the top on the piece must be top at its centroid
            assert any(all(FL.lin(g, v) >= FL.lin(f, v) for f in fs for v in P) for g in cands), \
                "piece without a single top"
    assert tot == FL.area(dom), "areas do not add up"
    bb = [(min(v[0] for v in P), max(v[0] for v in P), min(v[1] for v in P), max(v[1] for v in P)) for P in polys]
    for i in range(len(polys)):
        for j in range(i + 1, len(polys)):
            if bb[i][1] <= bb[j][0] or bb[j][1] <= bb[i][0] or bb[i][3] <= bb[j][2] or bb[j][3] <= bb[i][2]:
                continue
            Q = polys[i]
            P = polys[j]
            n = len(P)
            for k in range(n):        # clip Q by the inner half-planes of P's edges (P is ccw)
                a_, b_ = P[k], P[(k + 1) % n]
                hf = (a_[0] * b_[1] - a_[1] * b_[0], a_[1] - b_[1], b_[0] - a_[0])
                Q = FL.clip(Q, hf)
                if len(Q) < 3:
                    break
            assert len(Q) < 3 or FL.area(Q) == 0, "overlapping pieces"
            TILING["pairs"] += 1
    TILING["planes"] += 1
    TILING["pieces"] += len(polys)


def enumerate_plane(plane, rows):
    pname, chart, mp, clips, drop_m0, pn = plane
    rowfuncs = []
    for r in rows:
        rowfuncs.append(sorted({restrict(k, mp) for k in G3[chart][r]}))
    if drop_m0:
        rowfuncs.append(sorted({restrict(k, mp) for k in G3[chart]["sgn_m"]}))
    box = bound_box(rows + (["sgn_m"] if drop_m0 else []), chart, mp)
    dom = box
    for top, oth in clips:
        ft, fo = restrict(top, mp), restrict(oth, mp)
        dom = FL.clip(dom, (ft[0] - fo[0], ft[1] - fo[1], ft[2] - fo[2]))
    for dk in DOMAIN.get(pname, []):
        dom = FL.clip(dom, restrict(dk, mp))
    if len(dom) < 3 or FL.area(dom) == 0:
        return {}
    polys = FL.refine(rowfuncs, dom)
    check_tiling(rowfuncs, dom, polys)
    pts = FL.sample_points(polys)
    cells = {}
    allrows = rows + (["sgn_m"] if drop_m0 else [])
    for p in pts:
        y = to3(mp, p)
        if drop_m0 and y[0] == 0:
            continue
        # points on the domain clip boundary belong to the neighbouring plane as well; keep them (merged by key)
        sig = signature(allrows, chart, y)
        key = (chart, pname if (pname in EXTRA or pname in DOMAIN) else ("xzP" if chart == "xz" else chart), sig)
        if key not in cells:
            cells[key] = y
    return cells


def hull(chart, sig, plane):
    """affine hull of a cell from its ties: returns (free param names, {var: (const, {param: coef})})"""
    var = ["w", "d", "m"]          # rref order: dependents taken from the left, so m stays free when possible
    eqs = []
    for r, tops in sig:
        k0 = tops[0]
        for k in tops[1:]:
            dk = [k[i] - k0[i] for i in range(4)]
            eqs.append([Fr(dk[3]), Fr(dk[2]), Fr(dk[1]), Fr(dk[0])])
    for e in EXTRA.get(plane, []):
        eqs.append([Fr(e[3]), Fr(e[2]), Fr(e[1]), Fr(e[0])])
    if chart == "x":
        eqs.append([Fr(1), Fr(0), Fr(0), Fr(0)])      # w absent: pin to 0 (no group depends on it)
    if chart == "z":
        eqs.append([Fr(0), Fr(0), Fr(1), Fr(0)])      # m absent: pin to 0
    M, piv = FL.rref(eqs, 3)
    for row in M:
        if all(v == 0 for v in row[:3]) and row[3] != 0:
            return None
    free = [var[c] for c in range(3) if c not in piv]
    expr = {}
    for i, c in enumerate(piv):
        row = M[i]
        expr[var[c]] = (-row[3], {var[j]: -row[j] for j in range(3) if j not in piv and row[j] != 0})
    for v in free:
        expr[v] = (Fr(0), {v: Fr(1)})
    return free, expr


def subst_poly(p, expr):
    g = FL.G
    sub = []
    for n in FL.VARS:
        if n in ("m", "d", "w"):
            c, lin_ = expr[n]
            q = FL.CTX.constant(FL.fmpq(c.numerator, c.denominator))
            for v, a in lin_.items():
                q += g[v] * FL.fmpq(a.numerator, a.denominator)
            sub.append(q)
        else:
            sub.append(g[n])
    return p.compose(*sub)


def cell_ineqs(chart, sig, expr, plane=None):
    """strict inequalities (top - other > 0) as affine forms in the free params: list of (const, {param: coef})"""
    out = []
    for dk in DOMAIN.get(plane, []):
        c = Fr(dk[0])
        lin_ = {}
        for coef, v in zip(dk[1:], ("m", "d", "w")):
            if coef:
                c0, l0 = expr[v]
                c += coef * c0
                for pv, a in l0.items():
                    lin_[pv] = lin_.get(pv, 0) + coef * a
        lin_ = {k_: v for k_, v in lin_.items() if v != 0}
        if not lin_ and c <= 0:
            return None
        if lin_:
            out.append((c, lin_))
    for r, tops in sig:
        k0 = tops[0]
        for k in G3[chart][r]:
            if k in tops:
                continue
            dk = [k0[i] - k[i] for i in range(4)]
            c = Fr(dk[0])
            lin_ = {}
            for coef, v in zip(dk[1:], ("m", "d", "w")):
                if coef:
                    c0, l0 = expr[v]
                    c += coef * c0
                    for pv, a in l0.items():
                        lin_[pv] = lin_.get(pv, 0) + coef * a
            lin_ = {k_: v for k_, v in lin_.items() if v != 0}
            if not lin_ and c <= 0:
                return None        # empty (cannot happen for a sampled cell)
            if lin_:
                out.append((c, lin_))
    return out


SVARS = ["y"] + FL.PROF + ["X", "L", "Z", "b", "h", "m", "d", "w"]


def sing_poly(p):
    s = str(p).replace("^", "^")
    return s


def presolve(faces):
    """h = 1 (dilation: h has weight 2); then repeatedly solve a face that is linear in a profile constant with a
    coefficient that is a nonzero constant times a monomial in the guarded X, L, Z, b (no exponent symbols):
    p = -r/c, substituted into the other faces with c^deg cleared.  Equivalent on the guard locus."""
    g = FL.G
    ih = FL.VARS.index("h")
    sub = [g[n] if n != "h" else FL.ONE for n in FL.VARS]
    F = [f.compose(*sub) for f in faces]
    F = [f for f in F if f != 0]
    solved = []
    guarded = {FL.VARS.index(n) for n in ("X", "L", "Z", "b")}
    changed = True
    while changed:
        changed = False
        for fi, f in enumerate(F):
            for pn in FL.PROF:
                ip = FL.VARS.index(pn)
                if f.degrees()[ip] != 1:
                    continue
                c = f.derivative(pn)
                if len(c) != 1:
                    continue
                (ex,), (co,) = c.monoms(), c.coeffs()
                if any(e and k not in guarded for k, e in enumerate(ex)):
                    continue
                r = f - c * g[pn]
                newF = []
                for k, h_ in enumerate(F):
                    if k == fi:
                        continue
                    dg = h_.degrees()[ip]
                    if dg == 0:
                        newF.append(h_)
                        continue
                    parts = {}
                    for mex, mco in zip(h_.monoms(), h_.coeffs()):
                        e = mex[ip]
                        m2 = list(mex)
                        m2[ip] = 0
                        parts[e] = parts.get(e, FL.CTX.constant(0)) + FL.CTX.from_dict({tuple(m2): mco})
                    tot = FL.CTX.constant(0)
                    for e, q in parts.items():
                        tot += q * (-r) ** e * c ** (dg - e)
                    if tot != 0:
                        newF.append(tot)
                solved.append(pn)
                F = newF
                changed = True
                break
            if changed:
                break
    return F, solved


def decide(faces, chart, free, timeout=120):
    guards = ["b", "L"] + (["X"] if chart != "z" else []) + (["Z"] if chart != "x" else [])
    F, solved = presolve(faces)
    if any(f.is_constant() for f in F):
        return {"unit": True, "presolved": solved, "E1": "1", "E2": "1"}
    gens = [sing_poly(f) for f in F]
    if not gens:
        return {"unit": False, "empty": True, "presolved": solved, "E1": "0", "E2": "0"}
    gens.append("y*" + "*".join(guards) + "-1")
    prof = "*".join(["y"] + [p_ for p_ in FL.PROF if p_ not in solved])
    elim2 = "*".join(v for v in ("X", "L", "Z", "b") if True)
    head = SG.ring(0, SVARS, "dp") + "\noption(redSB);\n" + "ideal I = " + ",\n".join(gens) + ";\n"
    run = SG.run(head + "ideal S = std(I);\n" + SG.emit("unit", "(size(S)==1) && (S[1]==1)") + "\n",
                 timeout=timeout)
    if not run.ok:
        return {"unit": None, "presolved": solved, "E1": "?", "E2": "?", "why": run.reason}
    if run.values["unit"].strip() == "1":
        return {"unit": True, "presolved": solved, "E1": "1", "E2": "1"}
    run = SG.run(head + "ideal E1 = eliminate(I, " + prof + ");\n" + SG.emit("E1", "E1") + "\n"
                 + "ideal E2 = eliminate(E1, " + elim2 + ");\n" + SG.emit("E2", "E2") + "\n", timeout=timeout)
    if not run.ok:
        return {"unit": False, "presolved": solved, "E1": "?", "E2": "?", "why": run.reason}
    return {"unit": False, "presolved": solved, "E1": run.values["E1"].strip(), "E2": run.values["E2"].strip()}


def rational_roots_1d(polys_txt, pv):
    import sympy as sp
    P = sp.Symbol(pv)
    roots = None
    for t in polys_txt:
        e = sp.sympify(t)
        if e.free_symbols <= {P} and e != 0:
            rs = set()
            if e.free_symbols:
                for fac, _ in sp.factor_list(e, P)[1]:
                    if sp.degree(fac, P) == 1:
                        rs.add(sp.solve(fac, P)[0])
            roots = rs if roots is None else roots & rs
    return roots


def inside(ineqs, point):
    for c, lin_ in ineqs:
        if c + sum(a * point[v] for v, a in lin_.items()) <= 0:
            return False
    return True


def analyse(cell_key, y, rows):
    chart, plane, sig = cell_key
    h = hull(chart, sig, plane)
    if h is None:
        return {"status": "inconsistent hull"}
    free, expr = h
    faces = []
    facetxt = {}
    for r, tops in sig:
        if r == "sgn_m":
            continue
        f = sum((G3[chart][r][k] for k in tops), FL.CTX.constant(0))
        f = subst_poly(f, expr)
        faces.append(f)
        facetxt[r] = str(f) if len(str(f)) < 400 else str(f)[:400] + "..."
    ineqs = cell_ineqs(chart, sig, expr, plane)
    if ineqs is None:
        return {"status": "excluded: outside the domain", "chart": chart, "plane": plane}
    ineqs_txt = [[str(c), {k: str(a) for k, a in l.items()}] for c, l in ineqs]
    res = {"chart": chart, "plane": plane, "dim": len(free), "free": free, "point": [str(v) for v in y],
           "hull": {v: [str(c), {k: str(a) for k, a in l.items()}] for v, (c, l) in expr.items()},
           "tops": {r: [list(k) for k in tops] for r, tops in sig}, "faces": facetxt, "ineqs": ineqs_txt}
    if any(f != 0 and f.is_constant() for f in faces):
        res["status"] = "excluded: constant face"
        return res
    d = decide(faces, chart, free)
    res.update({k: v for k, v in d.items()})
    if d.get("empty"):
        res["status"] = "survives: all faces vanish identically"
        return res
    if d["unit"] is None:
        res["status"] = "UNDECIDED (Singular: " + d.get("why", "") + ")"
        return res
    if d["unit"]:
        res["status"] = "excluded: unit ideal"
        return res
    if d["E2"] == "?":
        res["status"] = "UNDECIDED: not unit, elimination failed (" + d.get("why", "") + ")"
        return res
    E2 = [t for t in d["E2"].split(",") if t.strip() and t.strip() != "0"]
    if not E2:
        res["status"] = "survives"
        return res
    if len(free) == 0:
        res["status"] = "excluded: exponent ideal nonzero at a point" if E2 else "survives"
        return res
    if len(free) == 1:
        pv = free[0]
        roots = rational_roots_1d(E2, pv)
        if roots is None:
            res["status"] = "survives (E2 not univariate?)"
            return res
        ins = sorted(r for r in roots if inside(ineqs, {pv: Fr(int(r.p), int(r.q))}))
        res["roots"] = [str(r) for r in sorted(roots)]
        res["roots_inside"] = [str(r) for r in ins]
        res["status"] = ("survives at " + pv + " in " + str([str(r) for r in ins])) if ins else \
            "excluded: no rational exponent root in the cell"
        return res
    import sympy as sp
    P1, P2 = sp.symbols(free)
    eqs = [sp.sympify(t) for t in E2]
    sols = sp.solve(eqs, [P1, P2], dict=True)
    finite = all(len(sl) == 2 and all(v.free_symbols == set() for v in sl.values()) for sl in sols)
    if finite:
        ins = []
        for sl in sols:
            a, b_ = sl[P1], sl[P2]
            if a.is_rational and b_.is_rational:
                pt = {free[0]: Fr(int(a.p), int(a.q)), free[1]: Fr(int(b_.p), int(b_.q))}
                if inside(ineqs, pt):
                    ins.append(pt)
        res["roots_inside"] = [{k: str(v) for k, v in pt.items()} for pt in ins]
        res["status"] = ("survives at " + str(res["roots_inside"])) if ins else \
            "excluded: no rational exponent point in the cell"
        return res
    # positive-dimensional exponent conditions in a 2D cell: use univariate members (rational roots), slice, recurse
    for pv in free:
        other = [q for q in free if q != pv][0]
        uni = [e for e in eqs if e.free_symbols <= {sp.Symbol(pv)} and e != 0]
        if not uni:
            continue
        roots = rational_roots_1d([str(e) for e in uni], pv)
        found = []
        for r in sorted(roots):
            rv = Fr(int(r.p), int(r.q))
            rest = [sp.expand(e.subs(sp.Symbol(pv), r)) for e in eqs]
            rest = [e for e in rest if e != 0]
            # 1D slice of the cell: inequalities in the other parameter
            lo, hi, ok = None, None, True
            for c, lin_ in ineqs:
                c2 = c + lin_.get(pv, 0) * rv
                a2 = lin_.get(other, 0)
                if a2 == 0:
                    ok &= c2 > 0
                elif a2 > 0:
                    lo = -c2 / a2 if lo is None else max(lo, -c2 / a2)
                else:
                    hi = -c2 / a2 if hi is None else min(hi, -c2 / a2)
            if not ok or (lo is not None and hi is not None and lo >= hi):
                continue
            if not rest:
                found.append(f"{pv}={rv}, {other} in ({lo}, {hi})")
                continue
            rr = rational_roots_1d([str(e) for e in rest], other) or set()
            for q in sorted(rr):
                qv = Fr(int(q.p), int(q.q))
                if (lo is None or qv > lo) and (hi is None or qv < hi):
                    found.append(f"{pv}={rv}, {other}={qv}")
        res["roots_inside"] = found
        res["status"] = ("survives at " + "; ".join(found)) if found else \
            "excluded: the exponent conditions miss the cell (rational roots of " + str(uni[0]) + ")"
        return res
    res["status"] = "survives on an exponent curve: " + ";".join(E2)
    return res


def main(STAGES, OUT, planes=None):
    planes = planes or PLANES
    used = ["S"]
    survivors = None      # set of parent keys (signature restricted to earlier rows) that survived
    report = []
    for si, st in enumerate(STAGES):
        prev = list(used)
        used = used + [r for r in st if r not in used]
        print(f"\n######## stage {si+1}: rows {used}", flush=True)
        allcells = {}
        for plane in planes:
            t1 = time.time()
            cells = enumerate_plane(plane, used)
            for k, y in cells.items():
                allcells.setdefault(k, y)
            print(f"  plane {plane[0]}: {len(cells)} cells ({time.time()-t1:.1f} s)", flush=True)
        # coverage self-check: random rational points of every plane (inside its clip region, m != 0 where
        # required) must have a signature that the enumeration found
        import random
        rnd = random.Random(158 + si)
        miss = tested = 0
        for plane in planes:
            pname, chart, mp, clips, drop_m0, pn = plane
            allrows = used + (["sgn_m"] if drop_m0 else [])
            for _ in range(300):
                p_ = (Fr(rnd.randint(-4000, 4000), rnd.randint(1, 60)), Fr(rnd.randint(-4000, 4000), rnd.randint(1, 60)))
                ok = all(FL.lin((restrict(t_, mp)[0] - restrict(o_, mp)[0], restrict(t_, mp)[1] - restrict(o_, mp)[1],
                                 restrict(t_, mp)[2] - restrict(o_, mp)[2]), p_) >= 0 for t_, o_ in clips)
                ok = ok and all(FL.lin(restrict(dk, mp), p_) >= 0 for dk in DOMAIN.get(pname, []))
                y = to3(mp, p_)
                if not ok or (drop_m0 and y[0] == 0):
                    continue
                sig = signature(allrows, chart, y)
                key = (chart, pname if (pname in EXTRA or pname in DOMAIN) else ("xzP" if chart == "xz" else chart), sig)
                tested += 1
                if key not in allcells:
                    miss += 1
        print(f"  tiling check (exact): {TILING['planes']} planes, {TILING['pieces']} pieces, {TILING['pairs']} "
              f"overlapping-box pairs disjoint, areas add up, one top per row on every piece", flush=True)
        for k_ in TILING:
            TILING[k_] = 0
        print(f"  coverage self-check: {tested} random points, {miss} with a signature not enumerated", flush=True)
        if miss:
            print("  COVERAGE FAILURE", flush=True)
        nexts = set()
        n_ex = n_sv = n_skip = 0
        for key in sorted(allcells, key=lambda k: (k[0], k[1], str(k[2]))):
            chart, plane, sig = key
            parent = (chart, plane, tuple(s for s in sig if s[0] in prev or s[0] == "sgn_m"))
            if survivors is not None and parent not in survivors:
                n_skip += 1
                continue
            res = analyse(key, allcells[key], used)
            res["stage"] = si + 1
            res["rows"] = list(used)
            report.append(res)
            st_ = res["status"]
            if st_.startswith("excluded"):
                n_ex += 1
            else:
                n_sv += 1
                nexts.add(key)
            print(f"  [{chart}/{plane}] dim {res.get('dim')} free {res.get('free')} pt {res.get('point')}: {st_}",
                  flush=True)
            if not st_.startswith("excluded"):
                print(f"      E1: {res.get('E1','')[:600]}", flush=True)
                print(f"      E2: {res.get('E2','')[:300]}", flush=True)
        print(f"  stage {si+1}: examined {n_ex + n_sv}, excluded {n_ex}, surviving {n_sv}, "
              f"skipped (parent excluded) {n_skip}  [{time.time()-T0:.0f} s]", flush=True)
        survivors = nexts
    if OUT:
        with open(OUT, "w") as fh:
            json.dump(report, fh, indent=1)
    print(f"total {time.time()-T0:.1f} s")


if __name__ == "__main__":
    setup_engine1()
    main([s_.split(",") for s_ in sys.argv[1].split(";")], sys.argv[2] if len(sys.argv) > 2 else None)
