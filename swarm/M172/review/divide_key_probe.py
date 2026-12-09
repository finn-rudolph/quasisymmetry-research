#!/usr/bin/env python3
"""M172 referee: a probe of the `divide` step after a pivot on a hypothesis variable (unit 1).

`pivot` transforms every hypothesis but keeps its key; `divide` (by a monomial) asks only that each variable of the
monomial is a KEY of `nonzero` (check.py: `need(v in nonzero, ...)`), not that the key's polynomial is still that
variable (as `units()` does). After `pivot` on y (y -> x), y is fresh, so `define` may re-choose it (y := 0), and the
key "y" still licenses a division by y.

Certificate (built from cert/dreg_a5f03b8f_first.json like the lane's controls): nonzero {y: iy}; keep []; define
x := y; pivot def:x on y (unit 1: hypothesis y becomes x); define y := 0 (def:y = y); divide def:y by y (-> 1);
unit. It claims that y != 0 alone is contradictory, which is false (y = 1).
Second case (divide_by_key_fresh_variable), with a variable W that is not in the root system: keep []; define W := 1;
split W (zero child honest); nonzero child: keep []; define x := W; pivot def:x on W; define W := 0; divide def:W by W;
unit. It claims that the empty system is contradictory.

Runs it through the checkers of b36e5c5 and of the working tree, M152 and M155. Prints each verdict.
Run (repository root): SW_CORES=0-3 SW_MEM_GB=2 swarm/sw run M172 swarm/M172/review/divide_key_probe.py
"""
import copy
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
BEFORE = "b36e5c5"
certdir = ROOT / "swarm/M152/cert"
base = json.loads((certdir / "dreg_a5f03b8f_first.json").read_text())
base["input"]["dir"] = str((certdir / base["input"]["dir"]).resolve())

probes = {}
c = copy.deepcopy(base)
c["ring"]["vars"] += ["x", "y", "iy"]
c["nonzero"] = {"y": "iy"}
c["steps"] = [
    {"op": "keep", "eqs": []},
    {"op": "define", "var": "x", "expr": "y"},
    {"op": "pivot", "eq": "def:x", "var": "y"},
    {"op": "define", "var": "y", "expr": "0"},
    {"op": "divide", "eq": "def:y", "by": "y"},
    {"op": "unit", "cofactors": {"def:y": "1"}},
]
probes["divide_by_key_after_pivot_and_redefine"] = c

# the same with a variable that is not in the root system: define W, split W != 0, pivot W away, redefine W := 0
c = copy.deepcopy(base)
c["ring"]["vars"] += ["x", "W", "iW"]
c["nonzero"] = {}
c["steps"] = [{"op": "keep", "eqs": []}, {"op": "define", "var": "W", "expr": "1"},
              {"op": "split", "kind": "zero_nonzero", "poly": "W", "inverse": "iW",
               "zero": [{"op": "unit", "cofactors": {"def:W": "-1", "[W=0]": "1"}}],
               "nonzero": [{"op": "keep", "eqs": []}, {"op": "define", "var": "x", "expr": "W"},
                           {"op": "pivot", "eq": "def:x", "var": "W"}, {"op": "define", "var": "W", "expr": "0"},
                           {"op": "divide", "eq": "def:W", "by": "W"}, {"op": "unit", "cofactors": {"def:W": "1"}}]}]
probes["divide_by_key_fresh_variable"] = c

# control of the probe itself: the same without the pivot must FAIL (define y is then refused: y is not fresh)
c = copy.deepcopy(probes["divide_by_key_after_pivot_and_redefine"])
del c["steps"][2]
probes["same_without_pivot"] = c

tmp = Path(tempfile.mkdtemp(prefix="m172ref"))
for lane in ("M152", "M155"):
    old = tmp / f"check_{lane}_{BEFORE}.py"
    old.write_text(subprocess.run(["git", "show", f"{BEFORE}:swarm/{lane}/check.py"], cwd=ROOT, check=True,
                                  capture_output=True, text=True).stdout)
    for name, cert in probes.items():
        cp = tmp / f"{name}.json"
        cp.write_text(json.dumps(cert))
        for tag, chk in ((f"before ({BEFORE})", old), ("after (working tree)", ROOT / f"swarm/{lane}/check.py")):
            r = subprocess.run([sys.executable, str(chk), str(cp)], capture_output=True, text=True)
            line = next((ln for ln in r.stdout.splitlines() if ln.startswith(("PASS", "FAIL"))), r.stderr[-300:])
            print(f"{lane} {tag} {name}: {line.replace(str(tmp), 'TMP')[:230]}")
