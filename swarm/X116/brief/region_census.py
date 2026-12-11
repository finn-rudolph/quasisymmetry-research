"""X116 brief, first test part 1: census of M158's curve fan in the region of GermCellII.

Region: x bounded (pole order m <= 0, or x identically 0) and l polar (d > 0), exponents in units of nu(T), T = sqrt t.
Reads M158's stored cell lists (fan/curve_cells.json: chart A = xz, x, z; fan/refined_cells.json: quadrupole charts)
and prints, per chart and stage, how many cells lie in the region, how they are decided, and the survivors.
A cell is in the region if its sample point is (cells are open, convex and lie on one side of every tie plane; the
hull of each region cell is also printed when it touches the boundary m = 0 or d = 0).
"""
import json
import sys
from collections import Counter
from fractions import Fraction as Fr
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


def load(name):
    return json.load(open(ROOT / "swarm/M158/fan" / name))


def pt(c):
    return [Fr(v) for v in c["point"]]


def in_region(c, chart_x0):
    p = pt(c)
    if chart_x0:  # x identically 0: point = (0?, d, w) by M158's convention
        return p[1] > 0
    return p[0] <= 0 and p[1] > 0


def main():
    cells = load("curve_cells.json")
    print("M158 curve fan, chart A (xz, x, z):", len(cells), "cells")
    reg = []
    for c in cells:
        x0 = c["chart"] == "z"
        if in_region(c, x0):
            reg.append(c)
    print("in the region (x bounded or x == 0, l polar):", len(reg))
    cnt = Counter((c["stage"], c["chart"], c["status"].split(":")[0]) for c in reg)
    for k in sorted(cnt):
        print("  stage %s chart %-2s %-10s %d" % (k[0], k[1], k[2], cnt[k]))
    cnt2 = Counter((c["stage"], c["status"]) for c in reg)
    print("by decision:")
    for k in sorted(cnt2):
        print("  stage %s %-55s %d" % (k[0], k[1], cnt2[k]))
    rows_used = Counter(tuple(c["rows"]) for c in reg if c["status"].startswith("excluded"))
    print("rows of the excluding stage:", dict(rows_used))
    print("survivors of the last stage in the region:")
    last = max(c["stage"] for c in reg)
    for c in reg:
        if c["status"] == "survives" and c["stage"] == 2:
            print("  ", c["chart"], c["plane"], "dim", c["dim"], "point", c["point"], "free", c["free"], "E1:", c["E1"])
    # m = 0 plane only (x a unit): the case NoTransversalTX uses
    m0 = [c for c in reg if c["chart"] != "z" and Fr(c["point"][0]) == 0 and c["chart"] != "x" or
          (c["chart"] == "x" and Fr(c["point"][0]) == 0 and Fr(c["point"][1]) > 0)]
    print("of these, on the plane m = 0 (x a unit):", len(m0),
          dict(Counter((c["stage"], c["status"].split(":")[0]) for c in m0)))
    try:
        ref = load("refined_cells.json")
    except FileNotFoundError:
        print("refined_cells.json missing")
        return
    print("\nquadrupole charts (refined_cells.json):", len(ref), "cells")
    print("keys of a cell:", sorted(ref[0].keys()))
    cnt3 = Counter((c.get("chart"), c.get("stage"), c["status"].split(":")[0]) for c in ref)
    for k in sorted(cnt3, key=str):
        print("  ", k, cnt3[k])


if __name__ == "__main__":
    main()
