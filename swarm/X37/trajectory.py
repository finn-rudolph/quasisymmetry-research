# Last updated 2026-11-18 22:01 by X37
"""Extract F4 steps from msolve -v 2 traces, including an unfinished last step."""
import re

METRIC = re.compile(r"^\s*(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*x\s*(\d+)\s+([\d.]+)%")
TIMES = re.compile(r"(\d+) new\s+(\d+) zero\s+([\d.]+)\s*\|\s*([\d.]+)")


def steps(log):
    rows = []
    for line in log.splitlines():
        found = METRIC.match(line)
        if found:
            deg, selected, pairs, nrows, ncols = map(int, found.groups()[:5])
            timing = TIMES.search(line)
            rows.append([deg, selected, pairs, nrows, ncols,
                         float(timing[3]) if timing else None])
    return rows


def last_degree(log):
    # msolve flushes the selected degree and pair counts before it finishes building a matrix.
    selected = re.findall(r"^\s*(\d+)[ \t]+(?:\d+[ \t]+\d+(?:[ \t]|$)|compute kernel)", log, re.MULTILINE)
    return int(selected[-1]) if selected else None


def kernels(log):
    return [list(map(int,row)) for row in
            re.findall(r"^\s*(\d+)\s+compute kernel\s+(\d+)\s*x\s*(\d+)",log,re.MULTILINE)]


if __name__ == "__main__":
    import json
    import sys
    from pathlib import Path
    for path in map(Path, sys.argv[1:]):
        results = steps(path.read_text(errors="replace"))
        print(path.name, len(results), "last", results[-1:] or None)
        for deg in sorted({s[0] for s in results}):
            cuts = [s for s in results if s[0] == deg]
            largest = max(cuts, key=lambda s:s[3]*s[4])
            print(deg, len(cuts), largest[3:5])
