#!/usr/bin/env python3
"""dump the open branches of the square-root-spin first-exponent system (split on W^2 - 1) to work/"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import alt1  # noqa: E402

R = sys.argv[1]
cert, steps, d = alt1.fe_sqrt_steps(R)
cert["ring"]["vars"] += ["iW1"]
sp = {"op": "split", "kind": "zero_nonzero", "poly": "W^2 - 1", "inverse": "iW1"}
d0 = alt1.dump_open_first(cert, steps + [dict(sp, zero=[{"op": "open"}], nonzero=[{"op": "unit", "cofactors": {}}])])
d1 = alt1.dump_open_first(cert, steps + [dict(sp, zero=[{"op": "open"}], nonzero=[{"op": "open"}])])
tag = R.replace("/", "_")
out = alt1.LANE / "work"
(out / f"sqrt_R{tag}_steps.json").write_text(json.dumps({"cert": cert, "steps": steps}))
(out / f"sqrt_R{tag}_zero.json").write_text(json.dumps(d0))
(out / f"sqrt_R{tag}_nonzero.json").write_text(json.dumps(d1))
d = alt1.dump_open(cert, steps)
(out / f"sqrt_R{tag}_all.json").write_text(json.dumps(d))
print("dumped", len(d0["eqs"]), len(d1["eqs"]), len(d["eqs"]))
