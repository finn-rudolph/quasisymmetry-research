"""M158: a second decision route for the cells that curve_fan.py excludes (stages 1 and 2), by sympy over QQ (no
Singular, no presolve), from the faces at h = 1 with the guard y*X*L*Z*b - 1 (X, Z dropped in the charts z, x):
  - "unit ideal": the grevlex Groebner basis is [1];
  - exclusions by the exponent conditions (1- and 2-dimensional cells): the lex Groebner basis with the exponent
    parameters last gives the exponent ideal; its rational points (all of them, by factoring) must miss the open cell.
The faces are rebuilt from engine 1's groups with the stored top groups and hull of each cell.
Usage: swarm/sw run M158 swarm/M158/fan/decide2.py scratch/M158/curve_s3.json [per-cell timeout s]
       swarm/sw run M158 swarm/M158/fan/decide2.py scratch/M158/refined.json 90 quad     (quadrupole charts)
       swarm/sw run M158 swarm/M158/fan/decide2.py scratch/M158/curve_s3.json 60 controls (positive controls)
"""
import json
import signal
import sys
import time
from fractions import Fraction as Fr

sys.path.insert(0, "swarm/M158/fan")
sys.path.insert(0, ".")
import fanlib as FL
import curve_fan as CF
import sympy as sp

rep = json.load(open(sys.argv[1]))
TO = int(sys.argv[2]) if len(sys.argv) > 2 else 120
if len(sys.argv) > 3 and sys.argv[3] == "quad":
    # the quadrupole charts (refined_fan.py's JSON): groups from engine2c.py, as in refined_fan.py
    import engine2c as E
    for ch in sorted({r["chart"] for r in rep}):
        CF.G3[ch] = E.groups(ch, ["C3", "L4_W11", "W30", "W31"], log=lambda s_: None)
else:
    CF.setup_engine1()


class TimeOut(Exception):
    pass


def alarm(*_):
    raise TimeOut()


signal.signal(signal.SIGALRM, alarm)
SY = {n: sp.Symbol(n) for n in FL.VARS}
agree = disagree = timeouts = 0
t0 = time.time()
EXP = {"m", "d", "w"}
ex_agree = ex_dis = skipped = 0
CONTROLS = len(sys.argv) > 3 and sys.argv[3] == "controls"
# controls: the stage-2 SURVIVORS of chart A; the unit route must find non-unit ideals, the exponent route must find
# the exponent points inside the cells that survive at isolated exponents (printed as DISAGREE / "not unit" lines)
for r in rep:
    st = r.get("status", "")
    if CONTROLS:
        if not (st.startswith("survives") and r["stage"] == 2):
            continue
        ex_rows = r if st.startswith("survives at") else None
    else:
        if not st.startswith("excluded") or r["stage"] > 2:
            continue
        ex_rows = r if st != "excluded: unit ideal" else None
    chart = r["chart"]
    expr = {v: (Fr(c), {k: Fr(a) for k, a in l.items()}) for v, (c, l) in r["hull"].items()}
    faces = []
    for row, tops in r["tops"].items():
        if row == "sgn_m":
            continue
        f = sum((CF.G3[chart][row][tuple(k)] for k in tops), FL.CTX.constant(0))
        f = CF.subst_poly(f, expr)
        faces.append(sp.sympify(str(f).replace("^", "**"), locals=SY).subs(SY["h"], 1))
    guards = [SY["b"], SY["L"]] + ([SY["X"]] if chart != "z" else []) + ([SY["Z"]] if chart != "x" else [])
    y = sp.Symbol("y_")
    polys = [sp.expand(f) for f in faces if f != 0] + [y * sp.Mul(*guards) - 1]
    gens = sorted(set().union(*[p.free_symbols for p in polys]), key=str)
    signal.alarm(TO)
    try:
        if ex_rows is not None:
            free = [sp.Symbol(v) for v in r["free"]]
            elim = [g for g in gens if g not in free]
            G = sp.groebner(polys, *(elim + free), order="lex", domain="QQ")
            signal.alarm(0)
            E2 = [g for g in G.exprs if g.free_symbols <= set(free)]
            ineqs = [(Fr(c), {k: Fr(a) for k, a in l.items()}) for c, l in r["ineqs"]]
            pts = None
            if list(G.exprs) == [1]:
                pts = []
            elif len(free) == 1:
                uni = [e for e in E2 if e != 0]
                assert uni, "no univariate exponent condition"
                g0 = sp.gcd_list(uni) if len(uni) > 1 else uni[0]
                pts = [{free[0].name: Fr(int(q.p), int(q.q))} for q in sp.Poly(g0, free[0]).ground_roots()
                       if q.is_rational]
            else:
                sols = sp.solve(E2, free, dict=True)
                if all(len(sl) == 2 and not any(v.free_symbols for v in sl.values()) for sl in sols):
                    pts = [{k.name: Fr(int(v.p), int(v.q)) for k, v in sl.items()} for sl in sols
                           if all(v.is_rational for v in sl.values())]
                else:
                    # a univariate member in one parameter: each rational root gives a line; on it, the slice of the
                    # open cell and the remaining conditions (all rational roots, or the whole slice if none)
                    pts = []
                    uni = [(e, v) for e in E2 for v in free if e != 0 and e.free_symbols == {v}]
                    assert uni, f"exponent conditions not finite and not univariate: {E2}"
                    e0, pv = uni[0]
                    ov = [v for v in free if v != pv][0]
                    for q in sp.Poly(e0, pv).ground_roots():
                        if not q.is_rational:
                            continue
                        qv = Fr(int(q.p), int(q.q))
                        lo = hi = None
                        ok = True
                        for c, l in ineqs:
                            c2, a2 = c + l.get(pv.name, 0) * qv, l.get(ov.name, 0)
                            if a2 == 0:
                                ok &= c2 > 0
                            elif a2 > 0:
                                lo = -c2 / a2 if lo is None else max(lo, -c2 / a2)
                            else:
                                hi = -c2 / a2 if hi is None else min(hi, -c2 / a2)
                        if not ok or (lo is not None and hi is not None and lo >= hi):
                            continue
                        rest = [sp.expand(e.subs(pv, q)) for e in E2]
                        rest = [e for e in rest if e != 0]
                        if not rest:
                            mid = (lo + hi) / 2 if lo is not None and hi is not None else \
                                (lo + 1 if lo is not None else (hi - 1 if hi is not None else Fr(0)))
                            pts.append({pv.name: qv, ov.name: mid})
                            continue
                        g1 = sp.gcd_list(rest) if len(rest) > 1 else rest[0]
                        if g1.free_symbols != {ov}:
                            continue
                        for q2 in sp.Poly(g1, ov).ground_roots():
                            if q2.is_rational:
                                pts.append({pv.name: qv, ov.name: Fr(int(q2.p), int(q2.q))})
            inside = [pt for pt in pts if CF.inside(ineqs, pt)]
            if inside:
                ex_dis += 1
                print(f"  DISAGREE {chart}/{r['plane']} point {r['point']}: rational exponent point(s) inside {inside}")
            else:
                ex_agree += 1
            continue
        G = sp.groebner(polys, *gens, order="grevlex", domain="QQ")
        signal.alarm(0)
        unit = list(G.exprs) == [1]
    except AssertionError as e:
        signal.alarm(0)
        skipped += 1
        print(f"  NOT RE-DECIDED {chart}/{r['plane']} point {r['point']}: {e}", flush=True)
        continue
    except TimeOut:
        timeouts += 1
        print(f"  TIMEOUT {chart}/{r['plane']} stage {r['stage']} point {r['point']}", flush=True)
        continue
    if unit:
        agree += 1
    else:
        disagree += 1
        print(f"  DISAGREE {chart}/{r['plane']} stage {r['stage']} point {r['point']}: sympy basis not unit", flush=True)
if CONTROLS:
    print("CONTROLS on the stage-2 survivors: each DISAGREE line above is the expected outcome (a survivor is not")
    print("excluded by the second route); a survivor counted under 'agree' would be a failure of the controls.")
print(f"unit-ideal exclusions re-decided by sympy: {agree} agree, {disagree} disagree")
print(f"exponent-condition exclusions re-decided by sympy: {ex_agree} agree, {ex_dis} disagree")
print(f"timeouts: {timeouts}; not re-decided (positive-dimensional exponent conditions): {skipped}  "
      f"[{time.time()-t0:.0f} s]")
