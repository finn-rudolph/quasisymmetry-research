"""M91: measure every run of the master suite one at a time (time and peak resident memory, both builds), so that the
suite's memory budget rests on measurements.  Each run is capped at --cap-mb (killed above it, reported as such).
Prints one line per run as it ends and a per-case summary (JSON) at the end.
Usage (repository root): SW_MEM_GB=2 swarm/sw run M91 swarm/M91/measure_suite.py [--cases REGEX] [--cap-mb 1200]
Last updated 2026-11-25 09:10 by M91 (Claude Opus 5.5)
"""
import argparse
import json
import os
import shutil
import sys
import tempfile

from qslib import msolve as M
from qslib import msolve_suite as Q

ap = argparse.ArgumentParser()
ap.add_argument("--cases", default=None)
ap.add_argument("--cap-mb", type=float, default=1200)
ap.add_argument("--out", default=None)
A = ap.parse_args()
ref = Q.reference_executable()
test = next(c for c in M.master_candidates() if os.path.isfile(c))
tmp = tempfile.mkdtemp(prefix="m91_measure_")
summary = {}
try:
    for c in Q.load_cases(pattern=A.cases):
        s = summary.setdefault(c.name, {"peak_mb": 0, "seconds": 0.0, "runs": 0, "over_cap": []})
        for pname in c.profiles:
            prof = Q.parse_profile(pname)
            jobs = [("ref", ref, None)] + [("test", test, v) for v in ([None, 0] if prof["elim"] else [None])]
            for role, exe, var in jobs:
                r = Q._run(exe, c.path, tmp, "m", prof, elim_drl=var, timeout=120, cap_mb=A.cap_mb)
                mb = (r.max_rss_kb or 0) / 1024
                s["peak_mb"] = max(s["peak_mb"], round(mb))
                s["seconds"] = round(s["seconds"] + r.seconds, 2)
                s["runs"] += 1
                if not r.answer.ok:
                    s["over_cap"].append("%s %s %s: %s" % (pname, role, var, r.answer.reason[:60]))
                print("RUN %-26s %-14s %-4s drl=%-4s %7.2f s %7.0f MB %s" % (
                    c.name, pname, role, var, r.seconds, mb, r.answer.status if r.answer.ok else
                    "NO ANSWER " + r.answer.reason[:50]), flush=True)
finally:
    shutil.rmtree(tmp, ignore_errors=True)
print("SUMMARY " + json.dumps(summary))
if A.out:
    with open(A.out, "w") as fh:
        json.dump(summary, fh, indent=1)
