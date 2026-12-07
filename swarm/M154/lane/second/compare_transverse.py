"""M154 second derivation: the transverse linear forms from the chart equations (transverse_*.txt, written by
transverse_own.py) against the first test's (swarm/M154/brief/wall_normal_h0_*.txt), row by row, all 8 columns
(n0, n1, n2, v0, v1, v2, v3, T; the T column contains the free profiles omG, lGG, mGGG):
  first test C3 row (and its D-derivative)   vs  8 * (E1 row)
  first test W30 row (and its D-derivative)  vs  (R1 row) + (R2 row)
  first test W31 row                         vs  W31c row            (T^2 R2 - R1, one layer up)
  first test H40 row                         vs  sum of the R3..R7 rows
  first test H41, H43 rows                   vs  H41c, H43c rows     (odd polarizations of R3..R7, one layer up)
Prints the ratio (from the first nonzero entry) and the difference of the 8 entries (all 0 = identical row).
"""
from pathlib import Path
import sympy as sp

X, omG, lGG, mGGG = sp.symbols("X omG lGG mGGG")
for tag in ("a_2", "a_-2", "b_2", "b_-2"):
    mine = {}
    for ln in Path(f"swarm/M154/lane/second/transverse_{tag}.txt").read_text().splitlines():
        k, r = ln.split("|")
        mine[eval(k)] = sp.Matrix([[sp.sympify(e) for e in eval(r)]])
    first = {}
    for ln in Path(f"swarm/M154/brief/wall_normal_h0_{tag}.txt").read_text().splitlines():
        k, r = ln.split("|")
        first[eval(k)] = sp.Matrix([[sp.sympify(e) for e in eval(r)]])
    A = int(tag.split("_")[1])
    pairs = [(("C3", 0), 8 * mine[("E1_A", 0)]), (("C3", 1), 8 * mine[("E1_A", 1)]),
             (("W30", 0), mine[("R1_W12", 0)] + mine[("R2_W21", 0)]), (("W30", 1), mine[("R1_W12", 1)] + mine[("R2_W21", 1)]),
             (("W31", 0), mine[("W31c", 0)]),
             (("H40", 0), sum((mine[(n, 0)] for n in ("R3_H04", "R4_H13", "R5_H22", "R6_H31", "R7_H40")), sp.zeros(1, 8))),
             (("H41", 0), mine[("H41c", 0)]), (("H43", 0), mine[("H43c", 0)])]
    print(f"== {tag}")
    for k, m in pairs:
        f = first[k]
        # proportionality constant from the first nonzero entry
        i = next(j for j in range(8) if f[j] != 0)
        kap = sp.cancel(m[i] / f[i])
        diff = [sp.simplify(sp.expand(m[j] - kap * f[j])) for j in range(8)]
        print(f"   first-test {k} vs chart combination: ratio {kap}; difference (8 columns) {diff}")
