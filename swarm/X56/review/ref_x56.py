# Last updated 2026-11-27 16:09 by the referee of X56 (Claude Opus 5.5)
"""Referee re-derivation for X56 (R11 I112): the s = 0 graph and the corner Jacobian, without X56's code.

Run: swarm/sw run X56 swarm/X56/review/ref_x56.py [--jac]

1. Rebuild M48's 76 raw stage-10 rows of model J over Q (j48.build_raw, the trust base "model J").
2. Graph identity in RAW coordinates (no level-8 quotient): s = 0, k3v0 = -g1/12 - h^3/3, k8v0 free, every other raw
   unknown 0; h, g1, k4v0..k8v0 symbolic.  Substitution by own term filtering and sympy expansion (not flint compose).
   Fault injections: k8v1 = 1 (X49 REVIEW verdict 1: no graph through k8v1 != 0), k3v0 shifted, s = t != 0.
3. (--jac) Own level-8 quotient (Y, T; X49 REVIEW verdict 2), own elimination of Y, T by rows with constant
   coefficient, Jacobian of the quotient rows in (s, 15 normals) at the corner fibre of the graph (h = s = 0,
   k3v0 = -g1/12, other normals 0; g1, k4v0..k7v0 symbolic), and full column rank by kernel charts: for each column c
   the system {J v = 0, v_c = 1, g1*ig = 1} must be [1], by msolve in characteristic 0 (X56 used Singular minors); then mod 65521, 65519 and, exactly, Singular std over Q on the same charts.
Exits 3 if any check fails.
"""
import sys
import time
import hashlib
from fractions import Fraction

import sympy as sp

sys.path.insert(0, "swarm/M48")
import j48  # noqa: E402


def fail(msg):
    print("FAILED:", msg, flush=True)
    raise SystemExit(3)


def rows_as_dicts():
    _, names, rows, _, _ = j48.build_raw(10, "sym", "sym", 0, quiet=True)
    act = j48.active(rows, names)
    idx = [names.index(n) for n in act]
    out = []
    for r in rows:
        d = {}
        for m, c in r.terms():
            mm = tuple(m[i] for i in idx)
            d[mm] = d.get(mm, 0) + Fraction(int(c.p), int(c.q))
        out.append(d)
    return act, out


def substitute(rowdict, names, values):
    """values: name -> sympy expression; a name mapped to 0 kills every term containing it (own filter)."""
    zero = {i for i, n in enumerate(names) if values.get(n, None) == 0}
    tot = 0
    kept = 0
    for m, c in rowdict.items():
        if any(m[i] for i in zero):
            continue
        kept += 1
        term = sp.Rational(c.numerator, c.denominator)
        for i, e in enumerate(m):
            if e:
                term *= values[names[i]] ** e
        tot += term
    return sp.expand(tot), kept


def graph_values(names, syms, **over):
    h, g1 = syms["h"], syms["g1"]
    vals = {n: sp.Integer(0) for n in names}
    for n in ("h", "g1", "k4v0", "k5v0", "k6v0", "k7v0", "k8v0"):
        vals[n] = syms[n]
    vals["s"] = sp.Integer(0)
    vals["k3v0"] = -g1 / 12 - h ** 3 / 3
    vals.update(over)
    return vals


def graph_part(names, rows):
    syms = {n: sp.Symbol(n) for n in names}
    vals = graph_values(names, syms)
    print("raw rows:", len(rows), "terms:", sum(map(len, rows)), "coordinates:", len(names), flush=True)
    print("names:", " ".join(names), flush=True)
    kept_total = 0
    for i, r in enumerate(rows):
        v, kept = substitute(r, names, vals)
        kept_total += kept
        if v != 0:
            fail("row %d does not vanish on the raw graph: %s" % (i, str(v)[:200]))
    print("RAW GRAPH OK: all %d raw rows vanish identically on s = 0, k3v0 = -g1/12 - h^3/3, k8v0 free, other raw "
          "unknowns 0 (h, g1, k4v0..k8v0 symbolic); %d surviving terms summed" % (len(rows), kept_total), flush=True)
    controls = {"k8v1 = 1": {"k8v1": sp.Integer(1)},
                "k3v0 + 1/1000": {"k3v0": vals["k3v0"] + sp.Rational(1, 1000)},
                "s = t": {"s": sp.Symbol("t")}}
    for label, over in controls.items():
        cv = graph_values(names, syms, **over)
        bad = [i for i, r in enumerate(rows) if substitute(r, names, cv)[0] != 0]
        print("fault injection %-14s: %d rows nonzero (first %s)" % (label, len(bad), bad[:6]), flush=True)
        if not bad:
            fail("fault injection %s not detected" % label)


def quotient(names, rows):
    """Own level-8 quotient: every raw row = low + a*Y + d*T, Y = s k8v0 - (2h+s) k8v1 + beta k8v6, T = h k8v6."""
    syms = {n: sp.Symbol(n) for n in names}
    h, s, z = syms["h"], syms["s"], syms["k3v3"]
    beta = (4 * h ** 2 + 12 * h * s - 8 * z) / 7 + sp.Rational(1, 14)
    Y, T = sp.symbols("Y T")
    gens = [syms[n] for n in names]
    out = []
    for r in rows:
        P = sp.Poly(sum(sp.Rational(c.numerator, c.denominator) * sp.Mul(*[g ** e for g, e in zip(gens, m)])
                        for m, c in r.items()), *gens)
        e0, e1, e6 = (P.diff(syms[n]) for n in ("k8v0", "k8v1", "k8v6"))
        for n in ("k8v0", "k8v1", "k8v6"):
            for m in (P.diff(syms[n])).monoms():
                if any(m[names.index(k)] for k in ("k8v0", "k8v1", "k8v6")):
                    fail("a row is not linear in k8v0, k8v1, k8v6")
        a, rem = sp.div(e0, sp.Poly(s, *gens))
        if not rem.is_zero:
            fail("k8v0 coefficient not divisible by s")
        if (e1 + sp.Poly(2 * h + s, *gens) * a).as_expr() != 0:
            fail("k8v1 coefficient is not -(2h+s) a")
        dd, rem = sp.div(e6 - a * sp.Poly(beta, *gens), sp.Poly(h, *gens))
        if not rem.is_zero:
            fail("k8v6 coefficient minus a beta not divisible by h")
        low = P.as_expr().subs({syms["k8v0"]: 0, syms["k8v1"]: 0, syms["k8v6"]: 0})
        recon = low + a.as_expr() * (s * syms["k8v0"] - (2 * h + s) * syms["k8v1"] + beta * syms["k8v6"]) \
            + dd.as_expr() * h * syms["k8v6"]
        if sp.expand(recon - P.as_expr()) != 0:
            fail("decomposition does not reproduce the row")
        out.append((sp.expand(low), sp.expand(a.as_expr()), sp.expand(dd.as_expr())))
    # rows whose Y or T coefficient is a nonzero constant (own search, not X56's indices)
    yrows = [i for i, (_, a, d) in enumerate(out) if a.is_number and a != 0 and d == 0]
    trows = [i for i, (_, a, d) in enumerate(out) if d.is_number and d != 0 and a == 0]
    print("rows with constant Y coefficient (T-free):", yrows, "; constant T coefficient (Y-free):", trows, flush=True)
    if not yrows or not trows:
        fail("no constant pivot rows")
    iy, it = yrows[0], trows[0]
    Ysol = -out[iy][0] / out[iy][1]
    Tsol = -out[it][0] / out[it][2]
    proj = []
    for i, (low, a, d) in enumerate(out):
        if i in (iy, it):
            continue
        q = sp.expand(low + a * Ysol + d * Tsol)
        if q != 0:
            proj.append(q)
    print("own quotient: pivots rows", iy, it, "->", len(proj), "nonzero rows", flush=True)
    return syms, proj


def jac_part(names, rows):
    from qslib import msolve
    syms, proj = quotient(names, rows)
    lower = [n for n in names if n not in ("k8v0", "k8v1", "k8v6")]
    horizontal = ["h", "g1", "k4v0", "k5v0", "k6v0", "k7v0"]
    normals = [n for n in lower if n not in horizontal]
    print("normals (%d):" % len(normals), " ".join(normals), flush=True)
    g1 = syms["g1"]
    corner = {syms[n]: 0 for n in normals}
    corner[syms["h"]] = 0
    corner[syms["k3v0"]] = -g1 / 12
    # graph identity on the own quotient too (h symbolic)
    graph = {syms[n]: 0 for n in normals}
    graph[syms["k3v0"]] = -g1 / 12 - syms["h"] ** 3 / 3
    bad = [i for i, q in enumerate(proj) if sp.expand(q.xreplace(graph)) != 0]
    if bad:
        fail("own quotient rows %s do not vanish on the graph" % bad[:5])
    print("own quotient: graph identity OK on all", len(proj), "rows", flush=True)
    J = [[sp.expand(sp.diff(q, syms[n]).xreplace(corner)) for n in normals] for q in proj]
    free = sorted({str(x) for row in J for e in row for x in e.free_symbols})
    print("Jacobian %d x %d at the corner fibre; entries involve %s" % (len(J), len(normals), free), flush=True)
    vnames = ["v%d" % j for j in range(len(normals))]
    vs = sp.symbols(vnames)
    params = [p for p in ("g1", "k4v0", "k5v0", "k6v0", "k7v0") if p in free or p == "g1"]
    allvars = vnames + params + ["ig"]
    gens = [sp.Symbol(x) for x in allvars]
    eqs = []
    for row in J:
        e = sp.expand(sum(c * v for c, v in zip(row, vs)))
        if e != 0:
            eqs.append(e)
    print("kernel equations:", len(eqs), flush=True)

    base = eqs + [gens[allvars.index("g1")] * gens[-1] - 1]
    import tempfile
    import os
    tmp = tempfile.mkdtemp(prefix="ref_x56_")
    ok = True
    for j in range(len(normals)):
        polys = base + [vs[j] - 1]
        path = os.path.join(tmp, "kc%d.ms" % j)
        msolve.write_input(path, polys, 0, allvars)
        rep = msolve.lint_file(path)
        run = msolve.run_msolve(path, os.path.join(tmp, "kc%d.out" % j), timeout=300, threads=2, max_rss_gb=2)
        unit = run.answer.ok and run.answer.is_unit
        print("kernel chart v_%s = 1: %s; lint %s; %s" % (normals[j], "UNIT" if unit else "NOT UNIT / no answer",
                                                         "ok" if rep.ok else rep, run.summary()), flush=True)
        ok = ok and bool(unit)
        for prime in (65521, 65519):
            pp = os.path.join(tmp, "kc%d_%d.ms" % (j, prime))
            msolve.write_input(pp, polys, prime, allvars)
            rp = msolve.run_msolve(pp, pp + ".out", timeout=300, threads=2, max_rss_gb=2)
            up = rp.answer.ok and rp.answer.is_unit
            print("    mod %d: %s; %s" % (prime, "UNIT" if up else "NOT UNIT / no answer", rp.summary()), flush=True)
            ok = ok and bool(up)
        # exact over Q: Singular std (deterministic), the same chart
        from qslib import singular
        terms = [sp.Poly(e, *gens) for e in polys]
        fr = [{m: Fraction(int(sp.fraction(c)[0]), int(sp.fraction(c)[1])) for m, c in P.terms()} for P in terms]
        code = "\n".join([singular.ring(0, allvars), singular.ideal(fr, allvars, char=0),
                          "ideal B = std(I);", singular.emit("unit", "reduce(1, B) == 0")])
        rs = singular.run(code, timeout=300, max_rss_gb=2)
        us = rs.ok and str(rs.value("unit")).strip() == "1"
        print("    Singular over Q: %s; %s" % ("UNIT" if us else "NOT UNIT / failed", rs.summary()), flush=True)
        ok = ok and us
    if not ok:
        fail("some kernel chart is not [1]")
    print("JACOBIAN OK: rank %d (full column rank) at every corner-fibre point with g1 != 0: msolve char 0, 65521, "
          "65519; Singular std over Q (exact)" % len(normals), flush=True)


def main():
    t0 = time.time()
    names, rows = rows_as_dicts()
    print("exporter: j48.build_raw(10, sym, sym, 0); j48 sha256",
          hashlib.sha256(open("swarm/M48/j48.py", "rb").read()).hexdigest()[:16], flush=True)
    graph_part(names, rows)
    if "--jac" in sys.argv:
        jac_part(names, rows)
    print("total %.1f s" % (time.time() - t0), flush=True)


if __name__ == "__main__":
    main()
