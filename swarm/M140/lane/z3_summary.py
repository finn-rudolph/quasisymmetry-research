"""All real Z_3 points found (runs/zj_seed*.json): sign of D^2 k, symmetric or not, and the four order-4 functions
there (scaled by their gradient norms): a point of a curve component of Z_3 lying in Z_4 would show all four ~ 0."""
import json, glob
import numpy as np
import zj

rows = []
for f in sorted(glob.glob('swarm/M140/lane/runs/zj_seed*.json')):
    if 'trace' in f or '_mp_' in f:
        continue
    rows += [dict(r, file=f) for r in json.load(open(f)) if r['J'] == 3]
Z = np.array([r['z'] for r in rows])
F, Jm = zj.jacobian(Z, 4)
rn = np.linalg.norm(Jm, axis=2)
F4 = (F / rn)[:, 13:17]
F3 = (F / rn)[:, :13]
for r, f4, f3 in zip(rows, F4, F3):
    print('%-38s D2k %+9.4f D3k %+9.3f sym %.1e |Da| %.2f order<=3 res %.0e order-4 scaled %s' % (
        r['file'].split('/')[-1], r['D2k'], r['D3k'], r['sym'], r['Da'], np.abs(f3).max(),
        np.array2string(np.abs(f4), precision=1)))
d2 = np.array([r['D2k'] for r in rows]); sym = np.array([r['sym'] for r in rows]) < 1e-8
print('total %d real Z_3 points: non-symmetric +%d -%d, symmetric +%d -%d; min over points of max order-4: %.2e' % (
    len(rows), ((d2 > 0) & ~sym).sum(), ((d2 < 0) & ~sym).sum(), ((d2 > 0) & sym).sum(), ((d2 < 0) & sym).sum(),
    np.abs(F4).max(axis=1).min()))
