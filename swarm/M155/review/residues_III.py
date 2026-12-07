#!/usr/bin/env python3
"""Referee of M155: the residues of row 2 from MY leading equations (review/fin_III.json): the equations at each
residual's lowest order (R0-R2 at p^-3, R3-R7 at p^-4, Du, Dv at p^-2, De at p^-3, Da at p^-2), saturated by
dl, x0 (and w0 for the second ideal), eliminated to x0, w0 (Singular)."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from qslib import singular

HERE = Path(__file__).resolve().parent
d = json.loads((HERE / "fin_III.json").read_text())
low = {"R0_Xi": -3, "R1_W12": -3, "R2_W21": -3, "R3_H04": -4, "R4_H13": -4, "R5_H22": -4, "R6_H31": -4,
       "R7_H40": -4, "Du": -2, "Dv": -2, "De": -3, "Da": -2}
eqs = {k: v for k, v in d["eqs"].items() if k.split("[")[0] in low and int(k.split("[")[1][:-1]) == low[k.split("[")[0]]}
if len(sys.argv) > 1:      # a subset of the residuals: names separated by commas
    eqs = {k: v for k, v in eqs.items() if k.split("[")[0] in sys.argv[1].split(",")}
vs = sorted({v for s in eqs.values() for v in d["vars"] if v in s.replace("^", " ").replace("*", " ").split()})
print("leading equations:", sorted(eqs), "variables:", vs)
others = [v for v in vs if v not in ("x0", "w0")]
script = "\n".join([
    "LIB \"elim.lib\";",
    f"ring r = 0, ({','.join(others + ['x0', 'w0', 'ih', 'jh'])}), dp;",
    "ideal I = " + ",\n".join(s.replace(" ", "") for s in eqs.values()) + ", ih*dl*x0 - 1;",
    f"ideal E = eliminate(I, {'*'.join(others + ['ih'])});",
    "ideal J = I, jh*w0 - 1;",
    f"ideal F = eliminate(J, {'*'.join(others + ['ih', 'jh'])});",
    singular.emit("E", "E"), singular.emit("F", "F")])
run = singular.run(script, timeout=1100, max_rss_gb=3, cores="0-11")
print(run.summary())
if not run.ok:
    print("NOT OK:", run.reason)
    sys.exit(3)
print("elimination to (x0, w0), dl*x0 != 0:", run.values["E"])
print("elimination to (x0, w0), dl*x0*w0 != 0:", run.values["F"])
