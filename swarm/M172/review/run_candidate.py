#!/usr/bin/env python3
"""M172 referee: run the candidate fix (candidate_fix.py; patched copies in OUTDIR) on all stored certificates and on
the wrong certificates (the lane's control, two divide_key cases, both define_target_probe cases,
dilation_probe).
Required: every stored certificate PASSes, every probe FAILs.
Run (repository root): SW_CORES=0-3 SW_MEM_GB=2 SW_TIMEOUT=1800 swarm/sw run M172 swarm/M172/review/run_candidate.py OUTDIR
"""
import copy
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
out = Path(sys.argv[1])
subprocess.run([sys.executable, str(ROOT / "swarm/M172/review/candidate_fix.py"), str(out)], check=True,
               stdout=subprocess.DEVNULL)
chk = {lane: out / f"check_{lane}.py" for lane in ("M152", "M155")}


def verdict(lane, path):
    r = subprocess.run([sys.executable, str(chk[lane]), str(path)], capture_output=True, text=True)
    return next((ln for ln in r.stdout.splitlines() if ln.startswith(("PASS", "FAIL", "INCOMPLETE"))),
                r.stderr[-200:]).replace(str(out), "OUT").replace(str(ROOT) + "/", "")


def load(lane, name):
    d = ROOT / f"swarm/{lane}/cert"
    c = json.loads((d / name).read_text())
    c["input"]["dir"] = str((d / c["input"]["dir"]).resolve())
    return c


probes = []
spec = importlib.util.spec_from_file_location("controls_m152", ROOT / "swarm/M152/controls.py")
ctl = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ctl)
probes.append(("lane control pivot_unit_changes_pinned_hypothesis",
               dict(ctl.exploits(ROOT / "swarm/M152/cert"))["pivot_unit_changes_pinned_hypothesis"], ("M152", "M155")))
c = load("M152", "dreg_a5f03b8f_first.json")
c["ring"]["vars"] += ["x", "y", "iy"]
c["nonzero"] = {"y": "iy"}
c["steps"] = [{"op": "keep", "eqs": []}, {"op": "define", "var": "x", "expr": "y"},
              {"op": "pivot", "eq": "def:x", "var": "y"}, {"op": "define", "var": "y", "expr": "0"},
              {"op": "divide", "eq": "def:y", "by": "y"}, {"op": "unit", "cofactors": {"def:y": "1"}}]
probes.append(("divide_by_key_after_pivot_and_redefine", c, ("M152", "M155")))
# the same with a variable that is not in the root system: define W first, split W != 0, pivot W away, redefine W
c = load("M152", "dreg_a5f03b8f_first.json")
c["ring"]["vars"] += ["x", "W", "iW"]
c["nonzero"] = {}
c["steps"] = [{"op": "keep", "eqs": []}, {"op": "define", "var": "W", "expr": "1"},
              {"op": "split", "kind": "zero_nonzero", "poly": "W", "inverse": "iW",
               "zero": [{"op": "unit", "cofactors": {"def:W": "-1", "[W=0]": "1"}}],
               "nonzero": [{"op": "keep", "eqs": []}, {"op": "define", "var": "x", "expr": "W"},
                           {"op": "pivot", "eq": "def:x", "var": "W"}, {"op": "define", "var": "W", "expr": "0"},
                           {"op": "divide", "eq": "def:W", "by": "W"}, {"op": "unit", "cofactors": {"def:W": "1"}}]}]
probes.append(("divide_by_key_fresh_variable", c, ("M152", "M155")))
c = load("M152", "static_M146_6.4_scaling.json")
c["steps"] = [{"op": "keep", "eqs": []}, {"op": "define", "var": "a", "expr": "0"},
              {"op": "identity", "cofactors": {"def:a": "a^2*(2*lFG + omF*omG)"}, "target": "a^3*(2*lFG + omF*omG)"}]
probes.append(("static_target_redefined", c, ("M152", "M155")))
c = load("M155", "alt1_R1_first_exponent.json")
c["steps"] = [{"op": "keep", "eqs": []}, {"op": "define", "var": "rho", "expr": "0"},
              {"op": "exponent_identity", "target": "rho", "cofactors": {"def:rho": "1"}}]
probes.append(("exponent_redefined", c, ("M155",)))
probes.append(("dilation_inverse_in_hypothesis", json.loads((ROOT / "swarm/M172/review/dilation_probe.json").read_text()),
               ("M152", "M155")))
probes[-1][1]["input"]["dir"] = str((ROOT / probes[-1][1]["input"]["dir"]).resolve())

ok = True
tmp = out / "probes"
tmp.mkdir(exist_ok=True)
for name, cert, lanes in probes:
    p = tmp / f"{name.split()[-1]}.json"
    p.write_text(json.dumps(cert))
    for lane in lanes:
        v = verdict(lane, p)
        good = v.startswith("FAIL")
        ok &= good
        print(f"probe {name} ({lane} candidate): {v[:200]}  [{'ok' if good else 'WRONG: must FAIL'}]", flush=True)
for lane, certs in (("M152", "M152"), ("M155", "M152"), ("M155", "M155")):
    for path in sorted((ROOT / f"swarm/{certs}/cert").glob("*.json")):
        v = verdict(lane, path)
        good = v.startswith("PASS")
        ok &= good
        print(f"{certs}/{path.name} ({lane} candidate): {v[:110]}  [{'ok' if good else 'WRONG: must PASS'}]",
              flush=True)
print("CANDIDATE OK" if ok else "CANDIDATE WRONG")
