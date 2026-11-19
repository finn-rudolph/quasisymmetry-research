# Last updated 2026-11-18 22:01 by X37
"""Preserve compact progress for finished probes, including their last incomplete F4 step."""
import json
from pathlib import Path
from trajectory import kernels, last_degree, steps

runs = Path(__file__).resolve().parent / "runs"
for path in runs.glob("*.probe.json"):
    log = runs / (path.name.removesuffix(".probe.json") + ".log")
    if log.exists():
        rec = json.loads(path.read_text())
        trace = log.read_text(errors="replace")
        rec["steps"] = steps(trace)
        rec["last_degree"] = last_degree(trace)
        rec["kernels"] = kernels(trace)
        path.write_text(json.dumps(rec,indent=1)+"\n")
