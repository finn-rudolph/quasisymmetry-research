# Last updated 2026-11-18 23:06 by X37
"""Preserve compact progress for finished probes, including their last incomplete F4 step."""
import hashlib
import json
from pathlib import Path
from qslib.msolve import read_answer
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
        if rec["status"] == "unit":
            output = log.with_suffix(".out")
            answer = read_answer(output,mode="g2")
            assert answer.is_unit and list(answer.variables) == rec["variables"]
            with (runs/rec["input"]).open() as source:
                source.readline()
                assert int(source.readline()) == answer.char
            rec["unit_output"] = dict(prime=answer.char,basis=list(answer.basis),
                                      sha256=hashlib.sha256(output.read_bytes()).hexdigest())
        path.write_text(json.dumps(rec,indent=1)+"\n")
