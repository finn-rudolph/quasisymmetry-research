"""Report heavy Lake workers from build.sh, keeping each restart separate.

Run swarm/sw run X334 swarm/X334/cluster/times.py DIR with the returned pool logs.
Lake's Built line confirms completion. Sampled cpu_s, wall_s and peak_GiB are
lower bounds from the last observation of that process, including interrupted
builds. Missing observations or completion times are shown as dashes.
"""
import csv
import re
import sys
from pathlib import Path


def report(path):
    workers = {}
    with path.open() as f:
        for r in csv.DictReader(f, delimiter="\t"):
            workers[r["pid"]] = r
    done = {}
    log = path.with_suffix(".log")
    if log.exists():
        with log.open() as f:
            for line in f:
                m = re.search(r" Built (QS\.[.\w]+) \(([\d.]+)(m?s)\)", line)
                if m:
                    name = m[1].split(".")[-1]
                    assert name not in done, (log, name)
                    done[name] = float(m[2]) / (1000 if m[3] == "ms" else 1)
    rows = []
    for r in workers.values():
        name = Path(r["module"]).stem
        peak = int(r["peak_KiB"]) / 2**20
        wall = float(r["wall_s"])
        lake = done.pop(name, 0)
        if max(lake, wall) >= 180 or peak >= 16:
            rows.append((max(lake, wall), name, lake or "-", wall, r["cpu_s"], round(peak, 3)))
    for name, lake in done.items():
        if lake >= 180:
            rows.append((lake, name, lake, "-", "-", "-"))
    for _, *fields in sorted(rows, reverse=True):
        print(path.stem, *fields, sep="\t")


paths = sorted(Path(sys.argv[1]).glob("X334-[AB]-*.tsv"))
if not paths:
    sys.exit("No X334 build samples found")
print("run\tmodule\tlake_s\twall_s\tcpu_s\tpeak_GiB")
for path in paths:
    report(path)
