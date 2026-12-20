"""M297 referee. Reduced rows Q,C,M,N,A,B from X161's independent complex-disk derivation (not X162's exporter).

Raw rows Q2,C32,Q3,Q4,C42,C43 come from swarm/X161/complex_disk.py (use_norm=False). The reduced rows apply X151's
published multipliers (row_lifts.txt, drop43/42/Q4.txt) with X161's own derivation D, as X161 corner.py does for
Q,C,M. Any multipliers give differential consequences of the raw rows, so the reduced rows are valid equations
whatever the multipliers; the weights are checked in the chart (no negative order may occur).
Writes scratch/M297R_rows161.pkl: {name: str(poly)} in X161's variable names.
"""
import sys, re, time, pickle
sys.path.insert(0, "swarm/X161")
from complex_disk import Disk
from flint import fmpq_mpoly
from pathlib import Path

t0 = time.time()
d = Disk(use_norm=False)
raw = d.compute(4)
print("raw rows", {k: len(v) for k, v in raw.items()}, "%.0fs" % (time.time() - t0), flush=True)
p, t, x, n, L = d.get("P0 T0 X n L")
env = {}
for prefix, f in [("P", p + x), ("T", t + n * L ** 2)]:
    for i in range(10):
        env[prefix + str(i)] = f
        if i < 9:
            f = d.D(f)
ren = dict(x="X", nu="n", ni="h", ki="L")


def mult(text):
    text = re.sub(r"\b(x|nu|ni|ki)\b", lambda m: ren[m[0]], text)
    return d.sub(fmpq_mpoly(text, d.ctx), **env)


tab = dict(raw)
cache = {}


def jet(label, j):
    key = (label, j)
    if key not in cache:
        cache[key] = d.D(jet(label, j - 1)) if j else tab[label]
    return cache[key]


base = Path("swarm/X151")
tab["Q"], tab["C"], tab["M"] = raw["Q2"], raw["C32"], raw["Q3"]
for line in (base / "row_lifts.txt").read_text().splitlines():
    first, _, rest = line.partition(" ")
    if re.fullmatch("[CM][QC][0-2]", first):
        label = {"C": "C32", "Q": "Q2"}[first[1]]
        tab[first[0]] = d.red(tab[first[0]] + mult(rest) * jet(label, int(first[2])))
print("lifts done %.0fs" % (time.time() - t0), flush=True)
for name, row in zip("NAB", ["C43", "C42", "Q4"]):
    f = raw[row]
    for line in (base / ("drop" + row.lstrip("C") + ".txt")).read_text().splitlines():
        h = re.fullmatch(r"([QCM])(1*) (.*)", line)
        if h:
            term, m = jet(h[1], len(h[2])), h[3]
        elif line.startswith("jet "):
            _, j, m = line.split(" ", 2)
            term = jet("Q", int(j))
        else:
            continue
        f = f - mult(m) * term
    tab[name] = d.red(f)
    print(name, "done %.0fs" % (time.time() - t0), flush=True)
out = {s: tab[s] for s in "QCMNAB"}
for s, f in out.items():
    for v in ("J", "u", "v", "y", "c03"):
        assert f.degrees()[d.pos[v]] <= 0, (s, v)
print("reduced", {k: len(v) for k, v in out.items()})
pickle.dump({"names": d.names, "rows": {s: str(f) for s, f in out.items()},
             "raw": {s: str(f) for s, f in raw.items()}}, open("scratch/M297R_rows161.pkl", "wb"))
print("total %.0fs" % (time.time() - t0))
