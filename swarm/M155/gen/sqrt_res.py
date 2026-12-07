#!/usr/bin/env python3
"""square-root spin R=2, branch W^2 != 1, 4W^2 != 1: the identity for g(rho) built by hand from two minors.
M:1,8,11 = (1/128)(rho-3)(rho-2) P1(W^2, rho), M:8,10,11 = (1/2048)(rho-3)(rho-2) W^2 P2(W^2, rho) (Da row
(2-rho, 0, 0) times the 2x2 minors of R1, C3, W11 in the columns UU, WW).  Singular lifts g0(rho) in
<P1, P2, (W^2-1) iW1 - 1, (4W^2-1) iW2 - 1> (four small generators); then
(rho-3)(rho-2) g0 = 128 a1 M:1,8,11 + 2048 a2 iW^2 M:8,10,11 - a2 (rho-3)(rho-2) P2 (W iW + 1) (W iW - 1) + ...
writes work/sqrt_R2_nonzero_nz_lift.json (target, cofactors by generator name)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from qslib.singular import run, emit  # noqa: E402

LANE = Path(__file__).resolve().parents[1]
d = json.loads((LANE / "work" / "sqrt_R2_nonzero.json").read_text())
M1, M2 = d["eqs"]["M:1,8,11"], d["eqs"]["M:8,10,11"]
body = f"""ring r = 0, (W, rho, iW, iW1, iW2), dp;
poly M1 = {M1};
poly M2 = {M2};
poly P1 = M1*128 / ((rho-3)*(rho-2));
poly P2 = M2*2048 / ((rho-3)*(rho-2)*W^2);
if (P1*(rho-3)*(rho-2) != 128*M1) {{ ERROR("P1"); }}
if (P2*(rho-3)*(rho-2)*W^2 != 2048*M2) {{ ERROR("P2"); }}
ideal J = P1, P2, (W^2-1)*iW1 - 1, (4*W^2-1)*iW2 - 1;
ideal E = eliminate(J, W*iW*iW1*iW2);
poly g0 = E[1];
matrix T = lift(J, g0);
poly chk = T[1,1]*J[1] + T[2,1]*J[2] + T[3,1]*J[3] + T[4,1]*J[4] - g0;
{emit("g0", "g0")}
{emit("chk", "chk")}
{emit("a1", "T[1,1]")}
{emit("a2", "T[2,1]")}
{emit("b1", "T[3,1]")}
{emit("b2", "T[4,1]")}
{emit("P2", "P2")}
print("FAC " + string(factorize(g0)));
"""
r = run(body, timeout=900, max_rss_gb=1.2)
if not r.ok:
    print(r.reason, r.errors[-500:], r.output[-500:])
    sys.exit(3)
v = {k: x.strip() for k, x in r.values.items()}
assert v["chk"] == "0"
for line in r.output.splitlines():
    if line.startswith("FAC"):
        print(line[:600])
rr = "(rho-3)*(rho-2)"
cof = {"M:1,8,11": f"128*({v['a1']})",
       "M:8,10,11": f"2048*({v['a2']})*iW^2",
       "nonzero:W": f"-({v['a2']})*{rr}*({v['P2']})*(W*iW + 1)",
       "nonzero:W^2 - 1": f"{rr}*({v['b1']})",
       "nonzero:4*W^2 - 1": f"{rr}*({v['b2']})"}
target = f"{rr}*({v['g0']})"
out = LANE / "work" / "sqrt_R2_nonzero_nz_lift.json"
out.write_text(json.dumps({"target": target, "cofactors": cof}))
print("g0 =", v["g0"][:300])
print("wrote", out, sum(map(len, cof.values())), "chars")
