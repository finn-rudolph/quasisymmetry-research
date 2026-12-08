"""M162 referee: (V) on X89's own 24 rows (X88 referee's own.py exporter; a third export besides the brief writer's
raw files and the lane's M146 chart files).  Velocity grading a, u, v: 1, eta: 2 (X89's nominal degrees DEG).
For each row: the profile monomials in the top layer (h^0) and in the next layer (h^1), after
l_FG = (k - omF omG)/2.  Claims tested:
  top:  only omF (Prop. 5: the top depends on the profile only through G = (omF - 4)/(16tcd));
  next: only omF, k, omG, lGG and hF omG (hF never without an equal or higher power of omG).
Usage: swarm/sw run M162 swarm/M162/review/v_indep.py
"""
import sys
from collections import defaultdict
from pathlib import Path

from flint import fmpq_mpoly_ctx

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "swarm/X89"))
sys.path.insert(0, str(ROOT / "swarm/X88/review"))
from generators import DEGREES, data, own  # noqa: E402

names = [("k" if p == "lFG" else p) for p in own.PROF]
ctx = fmpq_mpoly_ctx.get(tuple(names))
G = dict(zip(names, ctx.gens()))
img = [G[n] for n in names]
img[own.PROF.index("lFG")] = (G["k"] - G["omF"] * G["omG"]) / 2
allok = True
for i in range(24):
    lay = {0: defaultdict(dict), 1: defaultdict(dict)}
    for (T, C, D, a, u, v, e, *prof), co in data(i):
        hp = DEGREES[i] - (a + u + v + 2 * e)
        if hp > 1:
            continue
        d = lay[hp][(T, C, D, a, u, v, e)]
        d[tuple(prof)] = d.get(tuple(prof), 0) + co
    occ = {}
    for hp in (0, 1):
        mons = set()
        for key, d in lay[hp].items():
            p = ctx.from_dict(d).compose(*img)
            for m in p.monoms():
                mons.add(tuple(int(x) for x in m))
        occ[hp] = mons
    j = {n: names.index(n) for n in names}
    top_ok = all(all(m[k] == 0 for k in range(len(names)) if names[k] != "omF") for m in occ[0])
    allowed = {"omF", "k", "omG", "lGG", "hF"}
    nxt_ok = all(all(m[k] == 0 for k in range(len(names)) if names[k] not in allowed) and m[j["hF"]] <= m[j["omG"]]
                 for m in occ[1])
    allok &= top_ok and nxt_ok
    show = lambda mons: sorted("*".join(f"{names[k]}^{m[k]}" if m[k] > 1 else names[k]
                                         for k in range(len(names)) if m[k]) or "1" for m in mons)
    print(f"row {i:2d}: top {show(occ[0])} ok={top_ok}; next {show(occ[1])} ok={nxt_ok}", flush=True)
print("(V) on X89's own rows:", "ALL OK" if allok else "FAILS")
