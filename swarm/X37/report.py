# Last updated 2026-11-18 22:33 by X37
"""Print the local benchmark table and recover the archived comparison rows."""
import argparse
import json
import re
from pathlib import Path

from trajectory import steps

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RUNS = HERE / "runs"
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("tags", nargs="*")
parser.add_argument("--at-degree", type=int)
parser.add_argument("--at-second", type=int)
parser.add_argument("--archive", action="store_true")
args = parser.parse_args()

if args.archive:
    def lines(rel, phrases):
        print(rel)
        for line in (ROOT / rel).read_text().splitlines():
            if any(phrase in line for phrase in phrases):
                print(line)
    lines("rounds/R1-R7/JOBS.md", ["172 / 200 GB", "in < 1 s. So AXP2b"])
    lines("swarm/X37/PRIOR_ART.md", ["Rerun today", "651 MB", "Reproduced today", "degree 13", "generator 40 min"])
    lines("swarm/M25/NOTES.md", ["03:52 Axis-type", "stage 10 exceeds"])
    if not args.tags:
        raise SystemExit(0)

tags = args.tags or sorted(path.name.removesuffix(".probe.json") for path in RUNS.glob("*.probe.json"))
print("| Input | Variables | Equations incl. guard | Outcome | Seconds | Peak MiB | Last / max degree | Largest printed matrix |")
print("|---|---:|---:|---|---:|---:|---:|---|")
for tag in tags:
    record = json.loads((RUNS / (tag+".probe.json")).read_text())
    meta = json.loads((RUNS / (record["input"]+".meta.json")).read_text())
    trace = record.get("steps")
    if trace is None:
        trace = steps((RUNS / (tag+".log")).read_text(errors="replace"))
    count = meta["polynomial_count"]
    if "variant" in meta:  # generic chart metadata excludes the last Rabinowitsch or saturation polynomial
        count += 1
    matrices = trace
    if args.at_degree is not None:
        matrices = [step for step in matrices if step[0] == args.at_degree]
    biggest = max(matrices,key=lambda s:s[3]*s[4],default=None)
    matrix = f"{biggest[3]} x {biggest[4]} (d{biggest[0]})" if biggest else "—"
    end = record.get("last_degree") or (trace[-1][0] if trace else None)
    degrees = [s[0] for s in trace] + [s[0] for s in record.get("kernels",[])]
    if end is not None:
        degrees.append(end)
    limits = f"{end} / {max(degrees)}" if degrees else "—"
    print(f'| {tag} | {len(meta["variables"])} | {count} | {record["status"]} | {record["seconds"]:.2f} | '
          f'{record["peak_kib"]/1024:.1f} | {limits} | {matrix} |')
    if args.at_second is not None:
        samples = [s for s in record["samples"] if s[0] <= args.at_second]
        if samples:
            # Child RSS is sampled; the elapsed time here starts at first observation of the solver.
            last = samples[-1]
            print(f'  RSS at {last[0]:.1f} s: {last[1]/1024:.1f} MiB; '
                  f'peak to that point {max(s[1] for s in samples)/1024:.1f} MiB')
