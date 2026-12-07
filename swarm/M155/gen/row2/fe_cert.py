#!/usr/bin/env python3
"""row 2: assemble cert/alt3_first_exponent.json from alt3.py fe_dump (work/row2/fe_steps.json) and lift.py's
lift over the rows C3, W11, Da (work/row2/fe_all_r245_lift.json)"""
import json
from pathlib import Path

LANE = Path(__file__).resolve().parents[2]
s = json.loads((LANE / "work" / "row2" / "fe_steps.json").read_text())
lift = json.loads((LANE / "work" / "row2" / "fe_all_r245_lift.json").read_text())
cert, steps = s["cert"], s["steps"]
cert["stratum"] = ("a type-(iii) place of a D-invariant curve (X75 alternative 3, all leading data at once: X73's three residues and the branch W0 = +-2 X0); "
                   "the first "
                   "exponent of X, M, Wt (p = t^(1/2)) outside the integers")
cert["case_split"] = (cert["case_split"].split(" This certificate")[0] +
                      " The leading equations (Da, C3, R0, R3, R1 + R2 at their formal orders) are pivoted: M0 = -2 X0, "
                      "omF = 10 W0^2 - 40 X0^2, lFG = -omF omG/2, mFGG, mGGG (X73's relations); the remaining R1 - R2 "
                      "and W11 leave X73's three residues T = 1/X0^2 (W0 = 0 or 16 W0^2 = 64 X0^2 - 29) and the branch W0 = +-2 X0 (S = 4, T = -154, omF = 0; M155 REVIEW error 1). That branch is not in X73's table because the raw W11 excludes it (lowest coefficient +-116 X0^3 there, M157 REVIEW); the row W11 of M146's set enters through M146's cleared De (32 De = c d t W11 modulo C3), whose leading coefficient carries X88's pivot c0 d0 = (4 X0^2 - W0^2)/4. alt3_finite.json closes W0 = +-2 X0 at p^-2. This certificate: the first-exponent step (clause P, D(p) = p^(1+kappa) Phi = p^0 Phi, D_shift kappa = -1) for all of them, with no split on W0:" +
                      " g(rho) from the 3x3 minor of the rows C3, W11, Da; its only positive rational root is 5.")
steps = steps + [{"op": "exponent_identity", "target": lift["target"], "cofactors": lift["cofactors"],
                  "conclusion": "all exponents of X, M, Wt in p = t^(1/2) are integers (clause P with D_shift -1)"}]
cert["steps"] = steps
out = LANE / "cert" / "alt3_first_exponent.json"
out.write_text(json.dumps(cert, indent=1))
print("wrote", out.name, out.stat().st_size, "bytes")
