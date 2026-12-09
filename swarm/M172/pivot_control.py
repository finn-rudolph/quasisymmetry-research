#!/usr/bin/env python3
"""M172: the pivot control (X93 REVIEW, "For other lanes", item 1) before and after the guard.

Builds the exploit `pivot_unit_changes_pinned_hypothesis` from swarm/M152/controls.py and runs it through the
checkers of commit BEFORE (no guard) and the working tree's (with the guard), for M152 and M155.
Required: BEFORE -> PASS (the control is a real exploit), working tree -> FAIL at the pivot guard.
Run (repository root): SW_CORES=0-3 SW_MEM_GB=2 swarm/sw run M172 swarm/M172/pivot_control.py
"""
import importlib.util
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BEFORE = "b36e5c5"
NAME = "pivot_unit_changes_pinned_hypothesis"

spec = importlib.util.spec_from_file_location("controls_m152", ROOT / "swarm/M152/controls.py")
ctl = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ctl)
cert = dict(ctl.exploits(ROOT / "swarm/M152/cert"))[NAME]
tmp = Path(tempfile.mkdtemp(prefix="m172"))
cp = tmp / f"exploit_{NAME}.json"
cp.write_text(json.dumps(cert))
ok = True
for lane in ("M152", "M155"):
    old = tmp / f"check_{lane}_{BEFORE}.py"
    old.write_text(subprocess.run(["git", "show", f"{BEFORE}:swarm/{lane}/check.py"], cwd=ROOT, check=True,
                                  capture_output=True, text=True).stdout)
    for tag, chk, want in ((f"before ({BEFORE})", old, "PASS"), ("after (working tree)", ROOT / f"swarm/{lane}/check.py",
                                                                   "FAIL")):
        r = subprocess.run([sys.executable, str(chk), str(cp)], capture_output=True, text=True)
        line = next((ln for ln in r.stdout.splitlines() if ln.startswith(("PASS", "FAIL"))), r.stderr[-200:])
        good = line.startswith(want) and (want == "PASS" or "pivot" in line)
        ok &= good
        print(f"{lane} {tag}: {line.replace(str(tmp), 'TMP')}  [{'ok' if good else 'WRONG: must be ' + want}]")
print("PIVOT CONTROL OK" if ok else "PIVOT CONTROL WRONG")
sys.exit(0 if ok else 1)
