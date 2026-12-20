"""M297 referee. Compare X162's reduced rows (the lane's) with rows161.py's (X161 raw rows + X151 multipliers)."""
import sys, pickle
sys.path.insert(0, "swarm/X162"); sys.path.insert(0, "swarm/X161")
from cartesian import raw, reduced, names as n162
from complex_disk import Disk
from flint import fmpq_mpoly
d = Disk(use_norm=False)
rows = pickle.load(open("scratch/M297R_rows161.pkl", "rb"))
assert rows["names"] == d.names
mine = {s: fmpq_mpoly(rows["rows"][s], d.ctx) for s in "QCMNAB"}
tab = reduced(raw(), width=6)
env = dict(d.g)
x, p, t, n, L = d.get("X P0 T0 n L")
for key, expr in [("P", p + x), ("T", t + n * L ** 2)]:
    for j in range(9):
        env[key + str(j)] = expr
        if j < 8:
            expr = d.D(expr)
alias = dict(ki="L", ni="h", x="X", nu="n")
mp = []
for s in n162:
    s2 = alias.get(s, s)
    v = env.get(s2)
    if v is None and s2 in d.g:
        v = d.g[s2]
    mp.append(v if v is not None else d.zero)
for s in "QCMNAB":
    f = tab[s]
    used = [nm for nm, e in zip(n162, f.degrees()) if e > 0]
    assert all(mp[n162.index(u)] is not None for u in used)
    g = d.red(f.compose(*mp))
    diff = g - mine[s]
    print(s, len(f), len(mine[s]), "difference terms", len(diff))
