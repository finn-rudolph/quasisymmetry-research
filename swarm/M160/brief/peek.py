"""Which profile constants occur in each order-0 row (M160 brief, a reading of the row files)."""
import common
from generators import data, own
for i in range(0, 24, 3):
    occ = set()
    lin = {}
    for ex, co in data(i):
        prof = ex[7:]
        for p, k in zip(own.PROF, prof):
            if k:
                occ.add(p)
        if sum(prof) == 1 and prof[own.PROF.index("hFFFF")] == 1:
            lin[ex[:7]] = co
        if sum(prof) == 1 and prof[own.PROF.index("hFFF")] == 1 and i == 0:
            lin[("hFFF",)+ex[:7]] = co
    print(i, own.ROWS[i//3], sorted(occ, key=own.PROF.index), "hFFFF-linear terms:", list(lin.items())[:4])
