#!/usr/bin/env python3
"""M172 referee: `define` re-chooses a variable that a closing target contains.

`define` asks only that the variable is fresh in the CURRENT equations and hypotheses. After `keep` (or a pivot) has
removed every equation that contains an original variable, `define` may give that variable a new value, and an
`identity` (or M155's `exponent_identity`) then proves its target at the new point, not at the original one. No pivot
is needed.

- static_target_redefined (from M152 cert/static_M146_6.4_scaling.json, target a^3*(2*lFG + omF*omG)):
  keep []; define a := 0; identity with cofactor a^2*(2*lFG + omF*omG) on def:a = a. Claims the target from no
  equation at all (false at a = 1, lFG = 1).
- exponent_redefined (from M155 cert/alt1_R1_first_exponent.json): keep []; define rho := 0; exponent_identity target
  rho with cofactor 1 on def:rho = rho. Claims "no first non-integral exponent" from no equation at all.

Runs each through the checkers of b36e5c5 and of the working tree. Prints each verdict.
Run (repository root): SW_CORES=0-3 SW_MEM_GB=2 swarm/sw run M172 swarm/M172/review/define_target_probe.py
"""
import copy
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
BEFORE = "b36e5c5"


def load(lane, name):
    d = ROOT / f"swarm/{lane}/cert"
    c = json.loads((d / name).read_text())
    c["input"]["dir"] = str((d / c["input"]["dir"]).resolve())
    return c


probes = []
c = load("M152", "static_M146_6.4_scaling.json")
c["steps"] = [{"op": "keep", "eqs": []}, {"op": "define", "var": "a", "expr": "0"},
              {"op": "identity", "cofactors": {"def:a": "a^2*(2*lFG + omF*omG)"}, "target": "a^3*(2*lFG + omF*omG)"}]
probes.append(("static_target_redefined", c, ("M152", "M155")))
c = load("M155", "alt1_R1_first_exponent.json")
c["steps"] = [{"op": "keep", "eqs": []}, {"op": "define", "var": "rho", "expr": "0"},
              {"op": "exponent_identity", "target": "rho", "cofactors": {"def:rho": "1"}}]
probes.append(("exponent_redefined", c, ("M155",)))
# controls of the probes: without the define the identity must fail (def:a / def:rho unknown)
for name, c, lanes in list(probes):
    c2 = copy.deepcopy(c)
    del c2["steps"][1]
    probes.append((name + "_without_define", c2, lanes))

tmp = Path(tempfile.mkdtemp(prefix="m172ref"))
old = {}
for lane in ("M152", "M155"):
    old[lane] = tmp / f"check_{lane}_{BEFORE}.py"
    old[lane].write_text(subprocess.run(["git", "show", f"{BEFORE}:swarm/{lane}/check.py"], cwd=ROOT, check=True,
                                        capture_output=True, text=True).stdout)
for name, cert, lanes in probes:
    cp = tmp / f"{name}.json"
    cp.write_text(json.dumps(cert))
    for lane in lanes:
        for tag, chk in ((f"before ({BEFORE})", old[lane]), ("after (working tree)", ROOT / f"swarm/{lane}/check.py")):
            r = subprocess.run([sys.executable, str(chk), str(cp)], capture_output=True, text=True)
            line = next((ln for ln in r.stdout.splitlines() if ln.startswith(("PASS", "FAIL"))), r.stderr[-300:])
            print(f"{lane} {tag} {name}: {line.replace(str(tmp), 'TMP')[:260]}")
