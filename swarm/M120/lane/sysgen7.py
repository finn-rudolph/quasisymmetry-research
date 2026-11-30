"""M120: the selected stage-(2M+3) equations of the astra-AX exporter for a cutoff M other than 6 (default 7:
stage 17), at a = 0, written in the format of lane/raw29.json to swarm/M120/scratch/lane/raw_m<M>.json.

Extra arguments fix variables by Singular expressions, e.g. `b=g` (the line b = g: the file then has no b; use it
with the line "0:1" of maccert.py / univ_probe.py, where s = g) or `b=0`.

`a=free` keeps a = -2 s0 as a variable (the system of part (i)); `a=g`, `a=2*g` etc. put it on a line.

Usage: swarm/sw run M120 swarm/M120/lane/sysgen7.py [M] [b=g] [a=free] [out=FILE]
"""
import json
import re
import sys
import time
from itertools import chain
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sysgen  # noqa: E402  (pins the exporter's sha256)
from sysgen import verify, SCR  # noqa: E402

M = int(sys.argv[1]) if len(sys.argv) > 1 else 7
fixed = {"a": 0}
tag = f"raw_m{M}"
outpath = None
for spec in sys.argv[2:]:                      # e.g. b=g (the line b = g, g symbolic) or b=0; out=FILE
    n, v = spec.split("=")
    if n == "out":
        outpath = Path(v)
        continue
    if (n, v) == ("a", "free"):                # part (i): a = -2 s0 stays a variable
        del fixed["a"]
        tag += "_afree"
        continue
    fixed[n] = v
    tag += f"_{n}{v.replace('/', 'o').replace('*', 'x').replace('-', 'm')}"
t0 = time.time()
captured = []
_singular = verify.singular


def _capture(program):
    lines = _singular(program)
    captured.append(lines)
    return lines


verify.singular = _capture
try:
    groups = verify.equations(M, fixed)
except RuntimeError as err:
    # verify.equations ends with a count check written for M <= 6 ([1, 2, 5, 8, 13]); for M = 7 the same Singular
    # program has run to its end marker and printed every selected coefficient: read them from its output.
    if str(err) != "Unexpected compatibility equation count" or M <= 6 or not captured:
        raise
    groups = {i: [] for i in range(2, M + 1)}
    for line in captured[-1]:
        if line.startswith("EQ "):
            _, grp, expr = line.split(" ", 2)
            groups[int(grp)].append(expr)
    print("count check of verify.equations skipped (M > 6); equations per group:", [len(groups[i]) for i in groups])
    assert [len(groups[i]) for i in groups][:5] == [1, 2, 5, 8, 13]
raw = list(chain.from_iterable(groups.values()))
names = sorted(set(re.findall(r"\b[a-z]\w*", " ".join(raw))))
out = outpath or SCR / f"{tag}.json"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps({"groups": groups, "names": names}))
print(f"M = {M}: groups", {k: len(v) for k, v in groups.items()}, "variables", names, f"{time.time() - t0:.0f} s; written to {out}")
