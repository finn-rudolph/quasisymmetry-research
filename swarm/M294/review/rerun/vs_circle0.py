"""M294. Consistency: my free-axis engine (free0_rows.json) specialized to a circle (P_i = T_i = 0, I2 = 0, sigma
constant) against M278's circle0.py terminal polynomials (same equations, different code), with M278's beta
derivative symbols set to zero (constant beta) and I2 = 0. Exact comparison of all c_i^(m), m = 2, 3, 4."""
import contextlib
import io
import json
import re
from flint import fmpq_mpoly_ctx, fmpq_mpoly

ns = {}
src = open("swarm/M278/circle0.py").read()
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(src, "circle0.py", "exec"), ns)
theirs = {}
for m in (2, 3, 4):
    h = ns["terminal"](m)
    for i in range(m):
        theirs[f"c{m}{i}"] = ns["coeff"](h, m - 1, i)
dat = json.load(open("scratch/M294_ref/free0_rows.json"))
names = dat.pop("names")
ring = fmpq_mpoly_ctx.get(names)
mine = {key: fmpq_mpoly(val, ring) for key, val in dat.items()}
zero_axis = {"SGP": 0}
zero_axis.update({s: 0 for s in names if re.fullmatch(r"[PT]\d+", s)})
zero_axis["I2"] = 0
zero_axis["B2m"] = 0   # circle0.py takes beta_2 mean-free
bad = 0
for key, f in theirs.items():
    # their ring: set beta derivative symbols to 0, I2 = 0
    tn = ns["names"]
    vals = {s: 0 for s in tn if re.fullmatch(r"B\w+p+", s)}
    vals["I2"] = 0
    vals["pp"] = 0   # forced by the degree-1 radial equation; my engine has pp = 0
    f0 = f.subs(vals)
    g0 = fmpq_mpoly(str(f0), ring) if str(f0) != "0" else ring.constant(0)
    mm = mine[key].subs(zero_axis)
    ok = (g0 - mm) == 0
    bad += not ok
    print(key, "terms", len(mm), "agree" if ok else "DIFFER")
assert not bad
print("PASS: free-axis engine on the circle = circle0.py (constant beta, I2 = 0)")
