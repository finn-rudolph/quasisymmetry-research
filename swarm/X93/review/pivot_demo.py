"""Referee demonstration (X93 review): the step logic of M152/M155 `pivot` accepts a false identity.

Branch: x*y - 1 = 0, x != 0 (inverse ix), y != 0 (inverse iy). Claim: y - 1 = 0. False at (x, y) = (1/2, 2).
Tree: split on ix - y (true at every point: ix = 1/x = y).
  zero child: pivot x*y - 1 on x with unit y. M152 maps the hypothesis x to y*(1/y) = 1 but keeps ix,
    so its generator becomes ix - 1, while the equation ix - y still holds: identity (ix - 1) - (ix - y) = y - 1.
  nonzero child: an honest unit closing.
Only the step logic is exercised (run_steps on a hand-made context, chart and residuals bypassed).
Run: SW_CORES=0-3 SW_MEM_GB=5 swarm/sw run X93 swarm/X93/review/pivot_demo.py
"""
import importlib.util
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]

STEPS = [{
    "op": "split", "kind": "zero_nonzero", "poly": "ix - y", "inverse": "j",
    "zero": [
        {"op": "pivot", "eq": "E", "var": "x", "unit": "y"},
        {"op": "identity", "cofactors": {"nonzero:x": "1", "[ix - y=0]": "-1"}, "target": "y - 1"},
    ],
    "nonzero": [
        {"op": "unit", "cofactors": {"nonzero:x": "ix*j - 1", "E": "-ix*j", "nonzero:ix - y": "-x*ix"}},
    ],
}]

for lane in ("M152", "M155"):
    spec = importlib.util.spec_from_file_location(f"check_{lane}", ROOT / f"swarm/{lane}/check.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    chk = mod.Checker(ROOT / "swarm/M152/cert/static_M148_prop2.json")
    chk.cert["ring"]["vars"] = ["x", "y", "ix", "iy", "j"]
    chk.cert["chart"] = {"kind": "laurent"}
    chk.inverse_pairs = []
    chk.make_ring()
    g = chk.gen
    eqs = {"E": g["x"] * g["y"] - 1}
    nonzero = {"x": (g["x"], "ix"), "y": (g["y"], "iy")}
    try:
        chk.run_steps(STEPS, eqs, nonzero, "demo")
        print(f"{lane}: run_steps ACCEPTED the tree (claim y - 1 = 0 on x*y = 1, x != 0, y != 0)")
    except mod.CheckError as e:
        print(f"{lane}: rejected: {e}")
    # the claim is false at a point of the branch
    x, y = Fraction(1, 2), Fraction(2)
    print(f"  at x = 1/2, y = 2: x*y - 1 = {x * y - 1}, x = {x}, y = {y}, target y - 1 = {y - 1}")
