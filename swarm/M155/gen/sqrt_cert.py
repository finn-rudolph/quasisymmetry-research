#!/usr/bin/env python3
"""assemble the square-root-spin first-exponent certificates from sqrt_dump.py's steps and sqrt_lift.py's lifts.
usage: sqrt_cert.py R          R = 4/3: one identity (work/sqrt_R4_3_all_lift.json)
                               R = 2: split on W^2 - 1, then 4 W^2 - 1 (work/sqrt_R2_zero_lift.json, work/sqrt_R2_nonzero_z_lift.json from
                               sqrt_lift.py, work/sqrt_R2_nonzero_nz_lift.json from sqrt_res.py)"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import alt1  # noqa: E402

R = sys.argv[1]
tag = R.replace("/", "_")
W = alt1.LANE / "work"
s = json.loads((W / f"sqrt_R{tag}_steps.json").read_text())
cert, steps = s["cert"], s["steps"]


def lift(br):
    return json.loads((W / f"sqrt_R{tag}_{br}_lift.json").read_text())


cert["id"] = f"c398917b/alt1/R{R}/sqrt-spin/first-exponent"
cert["stratum"] = (f"a type-(i) place of a D-invariant curve with square-root spin (t^(1/2) w -> W != 0) and spin "
                   f"R = {R}, h_F != 0, dl != 0; the first exponent of x, l, Wt = q w outside the semigroup "
                   f"(q = t^(1/2))")
cert["case_split"] = (
    "[58f63063] (X73's pole table; input, not regenerated) gives at a type-(i) pole of a D-invariant curve: nu(t) > 0, "
    "x and l = 2(a-c-d)+dl t bounded with limits X and R X; here the square-root-spin branch: t^(1/2) w -> W != 0 "
    "(w = c - d). h_F != 0 gives X != 0 and the dilation of (R2) normalizes X = 1 (hand, as in the bounded-spin "
    f"certificates). The spin values R = 4/3, 2 of this branch are from the table (input). Puiseux normal form: "
    "q = t^(1/2) (Hensel), x, l, Wt = q w in C[[q^(1/N)]] with x(0) = 1, l(0) = R, Wt(0) = W; D = -l t d/dt = "
    "-(l/2) q d/dq. This certificate: the first-exponent step (clause P of lemma_addendum.md) in q.")
cert["lemma_clause"] = "P (first exponent outside a semigroup; lemma_addendum.md) with T (twisted jets) and E"
cert["ring"]["vars"] = [v for v in cert["ring"]["vars"] if v != "iW1" or R == "2"]
if R == "2":
    z, zq, nq = lift("zero"), lift("nonzero_z"), lift("nonzero_nz")
    cert["ring"]["vars"] += ["iW2"]
    sp2 = {"op": "split", "kind": "zero_nonzero", "poly": "4*W^2 - 1", "inverse": "iW2",
           "zero": [{"op": "exponent_identity", "target": zq["target"], "cofactors": zq["cofactors"],
                     "conclusion": "W^2 = 1/4 (X75's Z^2 = 1): all exponents of x, l, Wt in q are integers"}],
           "nonzero": [{"op": "exponent_identity", "target": nq["target"], "cofactors": nq["cofactors"],
                        "conclusion": "W^2 not in {1, 1/4}: all exponents of x, l, Wt in q are integers"}]}
    sp = {"op": "split", "kind": "zero_nonzero", "poly": "W^2 - 1", "inverse": "iW1",
          "zero": [{"op": "exponent_identity", "target": z["target"], "cofactors": z["cofactors"],
                    "semigroup": ["1", "3/5"],
                    "conclusion": "W^2 = 1 (X75's Z^2 = 4): all exponents of x, l, Wt lie in the semigroup <1, 3/5> "
                                  "(q units)"}],
          "nonzero": [sp2]}
    steps = steps + [sp]
else:
    a = lift("all")
    steps = steps + [{"op": "exponent_identity", "target": a["target"], "cofactors": a["cofactors"],
                      "conclusion": "all exponents of x, l, Wt in q are integers"}]
cert["steps"] = steps
out = alt1.LANE / "cert" / f"alt1_R{tag}_sqrt_first_exponent.json"
out.write_text(json.dumps(cert, indent=1))
print("wrote", out, out.stat().st_size, "bytes")
