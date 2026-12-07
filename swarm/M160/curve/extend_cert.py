"""Copy an M155 Laurent certificate (series x, l, w of valuation 0, orders [0, N0]) to scratch/curve with the
series and all residual orders extended to N; the steps are dropped (probe9p.py only builds the equations).
Usage: extend_cert.py CERT N OUT"""
import json
import sys
from pathlib import Path

src, N, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
e = json.load(open(src))
ser = e["chart"]["series"]
vars_ = list(e["ring"]["vars"])
for s, spec in ser.items():
    assert spec["val"] == 0
    co = spec["coeffs"]
    new = [f"{s}{k}" for k in range(len(co), N+1)]
    spec["coeffs"] = co+new
    last = max(i for i, v in enumerate(vars_) if v in co)
    vars_[last+1:last+1] = new
e["ring"]["vars"] = vars_
for r in e["residuals"]:
    assert r["orders"][0] >= 0
    r["orders"] = [r["orders"][0], N]
e["id"] += f" (M160 probe copy, orders to {N}, steps dropped)"
e["steps"] = []
e["input"]["dir"] = str((Path(src).resolve().parent/e["input"]["dir"]).resolve())
json.dump(e, open(out, "w"))
print(out, vars_)
