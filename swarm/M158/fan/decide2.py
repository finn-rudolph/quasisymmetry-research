"""M158: a second decision route for the cells that curve_fan.py excludes by a unit ideal: sympy's Groebner basis over
QQ (no Singular, no presolve) of the faces at h = 1 with the guard y*X*L*Z*b - 1 (X, Z dropped in the charts z, x).
The faces are rebuilt from engine 1's groups with the stored top groups and hull of each cell.
Usage: swarm/sw run M158 swarm/M158/fan/decide2.py scratch/M158/curve_s3.json [per-cell timeout s]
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
CF.setup_engine1()


class TimeOut(Exception):
    pass


def alarm(*_):
    raise TimeOut()


signal.signal(signal.SIGALRM, alarm)
SY = {n: sp.Symbol(n) for n in FL.VARS}
agree = disagree = timeouts = 0
t0 = time.time()
for r in rep:
    if r.get("status") != "excluded: unit ideal":
        continue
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
        G = sp.groebner(polys, *gens, order="grevlex", domain="QQ")
        signal.alarm(0)
        unit = list(G.exprs) == [1]
    except TimeOut:
        timeouts += 1
        print(f"  TIMEOUT {chart}/{r['plane']} stage {r['stage']} point {r['point']}", flush=True)
        continue
    if unit:
        agree += 1
    else:
        disagree += 1
        print(f"  DISAGREE {chart}/{r['plane']} stage {r['stage']} point {r['point']}: sympy basis not unit", flush=True)
print(f"unit-ideal exclusions re-decided by sympy: {agree} agree, {disagree} disagree, {timeouts} timeouts "
      f"[{time.time()-t0:.0f} s]")
