"""M162-a referee: the additive radial-depth rule on X89's own 24 rows, in the variables (g, k, b, ...).
For every term of every row (after omF = 4 + g, lFG = (k - omF omG)/2, mFGG = b - omF lGG), the sum of the constants'
depths (g 3, k 5, hF 2, hFF 5, hFFF 8, hFFFF 11, omG 2, lFF 6, lGG 4, mGGG 6, b 7, mFFF 9, mFFG 8) is at most the
term's radial depth m = SDEG - (T + C + D) - vel (X89 Sec. 1).  Since the boundary Jacobian is depth 0 and profile-free,
the rule passes to every coefficient of the pivot solution and the residuals (depths and z-powers add).
Usage: swarm/sw run M162 swarm/M162/review/depth_rows.py
"""
import sys
from pathlib import Path
from flint import fmpq_mpoly_ctx
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "swarm/X89"))
sys.path.insert(0, str(ROOT / "swarm/X88/review"))
from generators import STATE_DEGREES, data, own  # noqa: E402
DEP = {"g": 3, "k": 5, "hF": 2, "hFF": 5, "hFFF": 8, "hFFFF": 11, "omG": 2, "lFF": 6, "lGG": 4, "mGGG": 6, "b": 7,
       "mFFF": 9, "mFFG": 8}
names = tuple(DEP)
ctx = fmpq_mpoly_ctx.get(names)
G = dict(zip(names, ctx.gens()))
img = {p: G[p] for p in own.PROF if p in G}
img["omF"] = 4 + G["g"]
img["lFG"] = (G["k"] - img["omF"] * G["omG"]) / 2
img["mFGG"] = G["b"] - img["omF"] * G["lGG"]
cache = {}
bad = tot = 0
slack0 = 0
for i in range(24):
    for (T, C, D, a, u, v, e, *prof), co in data(i):
        m = STATE_DEGREES[i] - (T + C + D) - (a + u + v + 2 * e)
        prof = tuple(prof)
        if prof not in cache:
            p = ctx.constant(1)
            for nm, x in zip(own.PROF, prof):
                if x:
                    p *= img[nm] ** x
            cache[prof] = max(sum(DEP[n] * int(x) for n, x in zip(names, mon)) for mon in p.monoms())
        tot += 1
        if cache[prof] > m:
            bad += 1
print(f"{tot} row terms: constant depth > radial depth in {bad}")
