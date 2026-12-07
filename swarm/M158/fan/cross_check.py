"""M158: cross-chart closing of the cancellation cells.
Chart A (x, l, z) cancellation cells all have w = d > 1 and Z_z = +-L (or +-(2X - L) at m = d): one Frenet quadrupole
q in {c, d} then has order g < d (its nominal order d).  The quadrupole charts c, d (x != 0) and c0, d0 (x == 0) are
complete charts, so such a place lies in a surviving cell of chart q with d > 1 and g < d.  This script checks, from
the refined transcript's JSON, that no surviving cell of a quadrupole chart contains a point with d > 1 and g < d
(exactly: for each survivor, the cell's affine hull, its strict inequalities and its exponent roots).
Usage: cross_check.py scratch/M158/refined.json
"""
import json
import sys
from fractions import Fraction as Fr

sys.path.insert(0, "swarm/M158/fan")
import fanlib as FL

rep = json.load(open(sys.argv[1]))
last = max(r["stage"] for r in rep)
bad = 0
for r in rep:
    if r["stage"] != last or r["status"].startswith("excluded"):
        continue
    free = r["free"]
    hull = {v: (Fr(c), {k: Fr(a) for k, a in l.items()}) for v, (c, l) in r["hull"].items()}
    ineqs = [(Fr(c), {k: Fr(a) for k, a in l.items()}) for c, l in r["ineqs"]]

    def aff(v):
        return hull[v]
    # constraints in the free params: d - 1 > 0, d - w > 0 (w is g here), plus the cell's inequalities
    cons = list(ineqs)
    for (c, l) in [(aff("d")[0] - 1, aff("d")[1]),
                   (aff("d")[0] - aff("w")[0], {k: aff("d")[1].get(k, 0) - aff("w")[1].get(k, 0)
                                               for k in set(aff("d")[1]) | set(aff("w")[1])})]:
        l = {k: v for k, v in l.items() if v != 0}
        cons.append((c, l))
    pts = []
    if "roots_inside" in r and r["roots_inside"]:
        # survives only at exponent roots: test those points
        for item in r["roots_inside"]:
            if isinstance(item, str):
                pts.append({free[0]: Fr(item)})
            elif isinstance(item, dict):
                pts.append({k: Fr(v) for k, v in item.items()})
    feasible = False
    if pts:
        for p in pts:
            if all(c + sum(a * p[k] for k, a in l.items()) > 0 for c, l in cons):
                feasible = True
    elif len(free) == 0:
        feasible = all(c > 0 for c, l in cons if not l) and all(not l for c, l in cons)
    else:
        # exact 2D/1D feasibility by polygon clipping in the free params (1D: second coordinate dummy)
        Bx = Fr(10 ** 6)
        poly = [(-Bx, -Bx), (Bx, -Bx), (Bx, Bx), (-Bx, Bx)]
        names = free + (["_"] if len(free) == 1 else [])
        strict_ok = True
        for c, l in cons:
            if not l:
                strict_ok &= c > 0
                continue
            f = (c, l.get(names[0], Fr(0)), l.get(names[1], Fr(0)))
            poly = FL.clip(poly, f)
            if not poly:
                break
        # strictness: a nonempty open set needs positive area (2D) or a nondegenerate segment (1D)
        if strict_ok and poly:
            if len(free) == 2:
                feasible = len(poly) >= 3 and FL.area(poly) != 0 and all(
                    any(c + l.get(names[0], 0) * p[0] + l.get(names[1], 0) * p[1] > 0 for p in poly)
                    for c, l in cons if l)
                if feasible:   # centroid strictly inside all
                    cen = FL.centroid(poly)
                    feasible = all(c + l.get(names[0], 0) * cen[0] + l.get(names[1], 0) * cen[1] > 0
                                   for c, l in cons)
            else:
                xs = sorted(p[0] for p in poly)
                mid = (xs[0] + xs[-1]) / 2
                feasible = xs[0] < xs[-1] and all(c + l.get(names[0], 0) * mid > 0 for c, l in cons)
    tag = "MEETS d>1, g<d" if feasible else "no point with d > 1 and g < d"
    if feasible:
        bad += 1
    print(f"[{r['chart']}/{r['plane']}] dim {r['dim']} pt {r['point']}: {tag}")
print("CROSS-CHART CHECK:", "PASS (no quadrupole-chart survivor in the cancellation region)" if bad == 0
      else f"{bad} survivors meet the cancellation region")
sys.exit(0 if bad == 0 else 3)
