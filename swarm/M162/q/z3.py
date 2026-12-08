"""M162: the Z/3 symmetry of the radial family on X89's line.  Hand derivation: dilation homogeneity of each raw row
(t:-2, c,d,a,u,v:1, eta:2, dl:3, constants: their dilation weights) and the radial exponents
m = SDEG - (state degree), n = DEG - (velocity degree) give 2m - 3n + 3(deg_C + deg_D + deg_dl) + dil(const) = K_i.
Hence m + 2 dil(const) is constant mod 3 on each row (C, D, dl, h, u, v, eta drop out mod 3).
Check: for each of the 24 rows (profiles symbolic, C, D symbolic), the set of values (m + 2 dil) mod 3.
Usage: swarm/sw run M162 swarm/M162/q/z3.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "swarm/X89/review"))
from indep_rows import rows as export  # noqa: E402
from indep_checks import DEG, SDEG, PROF  # noqa: E402

DIL = dict(hF=2, hFF=2, hFFF=2, hFFFF=2, omF=0, omG=-1, lFF=0, lFG=-1, lGG=-2, mFFF=0, mFFG=-1, mFGG=-2, mGGG=-3)
R = export(None, log=lambda s: None)
allok = True
for i, row in enumerate(R):
    res = set()
    for (T, C, Dd, a, u, v, e, *prof), co in row.items():
        vd = a + u + v + 2 * e
        m = SDEG[i] - (T + C + Dd) - vd
        dil = sum(DIL[p] * x for p, x in zip(PROF, prof))
        res.add((m + 2 * dil) % 3)
    allok &= len(res) == 1
    print(f"row {i:2d}: (m + 2 dil) mod 3 takes values {sorted(res)}", flush=True)
print("Z/3 OK: z -> zeta z, c -> zeta^(2 dil c) multiplies each row by a constant" if allok else "Z/3 FAILS")
