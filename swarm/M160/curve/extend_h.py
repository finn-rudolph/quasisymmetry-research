"""Copy a square-root-spin M155 certificate (series x, l, Wt) to scratch/curve with every series extended by EXTRA
coefficients and the H rows (R3..R7) declared to order HI; steps dropped (probe9e.py only builds the equations).
Used for alt1_R2_sqrt_finite_W0m1 / W0p1 with EXTRA = 6, HI = 11.  Usage: extend_h.py CERT EXTRA HI OUT"""
import json
import sys
from pathlib import Path

src, extra, hi, out = Path(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
e = json.load(open(src))
vars_ = e["ring"]["vars"]
for s, spec in e["chart"]["series"].items():
    co = spec["coeffs"]
    pre = {"x": "x", "l": "l", "Wt": "W"}[s]
    new = [f"{pre}{k}" for k in range(len(co), len(co)+extra)]
    spec["coeffs"] = co+new
    last = max(i for i, v in enumerate(vars_) if v in co)
    vars_[last+1:last+1] = new
for r in e["residuals"]:
    if r["name"][:2] in ("R3", "R4", "R5", "R6", "R7"):
        r["orders"] = [r["orders"][0], hi]
e["steps"] = []
e["id"] += f" (M160 probe copy, series +{extra}, H rows to order {hi}, steps dropped)"
e["input"]["dir"] = str((src.parent/e["input"]["dir"]).resolve())
json.dump(e, open(out, "w"))
