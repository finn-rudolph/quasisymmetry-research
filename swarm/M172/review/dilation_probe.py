#!/usr/bin/env python3
"""M172 referee: the dilation split with an inverse symbol that occurs in another HYPOTHESIS (not in an equation).

The rule on inverse weights (check.py `inverse_weights`) checks w(i_h) = -wt(h) only for inverse symbols that occur in
an equation. Here ix (inverse of x) occurs only in the hypothesis g = ix - y and is declared with weight 1, while x has
weight 0 (so the rescaling that keeps x*ix = 1 leaves ix alone). At z = 1 the true rescaled point has ix' = ix = 1/x
and y' = y/z = 1/x (because x*y = z), so g vanishes there: the branch z = 1 is empty although the branch is not.

Certificate (from cert/dreg_a5f03b8f_first.json): nonzero {x: ix}; keep []; define z := 2; define y with unit x
(x*y - z); split z (inverse iz): zero child honest (z = 0, z = 2); nonzero child: split ix - y (inverse j):
  zero child: ix = y gives z = x*y = x*ix = 1, against z = 2 (an honest unit);
  nonzero child: keep [def:y] (drops z = 2); dilation on z, weights z: 1, x: 0, y: 1, ix: 1;
    z = 0: contradicts z != 0; z = 1: x*y = 1, x*ix = 1, (ix - y)*j = 1 is empty (an honest unit there).
It claims that {z = 2, x*y = z, x != 0} is empty, which is false at x = 1, y = 2, z = 2.
Runs it through the checkers of b36e5c5, of the working tree and of the candidate copies (if OUTDIR is given).
Run (repository root): SW_CORES=0-3 SW_MEM_GB=2 swarm/sw run M172 swarm/M172/review/dilation_probe.py [OUTDIR]
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
BEFORE = "b36e5c5"
d = ROOT / "swarm/M152/cert"
c = json.loads((d / "dreg_a5f03b8f_first.json").read_text())
c["input"]["dir"] = str((d / c["input"]["dir"]).resolve())
c["ring"]["vars"] += ["x", "y", "z", "ix", "iz", "j"]
c["nonzero"] = {"x": "ix"}
c["steps"] = [
    {"op": "keep", "eqs": []},
    {"op": "define", "var": "z", "expr": "2"},
    {"op": "define", "var": "y", "unit": "x", "expr": "z"},
    {"op": "split", "kind": "zero_nonzero", "poly": "z", "inverse": "iz",
     "zero": [{"op": "unit", "cofactors": {"def:z": "-1/2", "[z=0]": "1/2"}}],
     "nonzero": [{"op": "split", "kind": "zero_nonzero", "poly": "ix - y", "inverse": "j",
                  "zero": [{"op": "unit", "cofactors": {"nonzero:x": "1", "def:y": "-1", "def:z": "-1",
                                                        "[ix - y=0]": "-x"}}],
                  "nonzero": [{"op": "keep", "eqs": ["def:y"]},
                              {"op": "split", "kind": "dilation", "var": "z",
                               "weights": {"z": "1", "x": "0", "y": "1", "ix": "1"},
                               "zero": [{"op": "unit", "cofactors": {"nonzero:z": "-1"}}],
                               "one": [{"op": "unit", "cofactors": {"nonzero:x": "j*y", "def:y": "-j*ix",
                                                                    "nonzero:ix - y": "-1"}}]}]}]}]
# the point that satisfies the root system (exact arithmetic), and the true rescaled point at z = 1
from fractions import Fraction as F
x, y, z = F(1), F(2), F(2)
ix = 1 / x
print(f"witness x=1, y=2, z=2: def:z = {z - 2}, def:y = {x * y - z}, x*ix-1 = {x * ix - 1}, z != 0, "
      f"ix - y = {ix - y} != 0; rescaled to z = 1 (weights x 0, y 1): y' = {y / z}, ix' = 1/x = {ix}, "
      f"g' = ix' - y' = {ix - y / z}")
tmp = Path(tempfile.mkdtemp(prefix="m172ref"))
cp = tmp / "dilation_inverse_in_hypothesis.json"
cp.write_text(json.dumps(c))
(ROOT / "swarm/M172/review/dilation_probe.json").write_text(json.dumps(c, indent=1).replace(str(ROOT) + "/", ""))
checkers = []
for lane in ("M152", "M155"):
    old = tmp / f"check_{lane}_{BEFORE}.py"
    old.write_text(subprocess.run(["git", "show", f"{BEFORE}:swarm/{lane}/check.py"], cwd=ROOT, check=True,
                                  capture_output=True, text=True).stdout)
    checkers += [(f"{lane} before ({BEFORE})", old), (f"{lane} after (working tree)", ROOT / f"swarm/{lane}/check.py")]
    if len(sys.argv) > 1:
        checkers.append((f"{lane} candidate", Path(sys.argv[1]) / f"check_{lane}.py"))
for tag, chk in checkers:
    r = subprocess.run([sys.executable, str(chk), str(cp)], capture_output=True, text=True)
    line = next((ln for ln in r.stdout.splitlines() if ln.startswith(("PASS", "FAIL"))), r.stderr[-300:])
    print(f"{tag}: {line.replace(str(tmp), 'TMP')[:220]}")
