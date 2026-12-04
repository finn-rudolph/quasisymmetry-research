"""M140 referee: the lane's Phi(p) = (Xi_4, M, L) (cubic recovery with frozen derivative, L from H22) against c*
of indep_rows_check.py (pointwise least squares on all 12 rows) at the lane's points."""
import json, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent / 'copy'))
import zj, zsym
ROOT = Path(__file__).resolve().parents[3]
res = json.load(open(ROOT / 'swarm/M140/review/indep_rows_check.json'))[2:]
L = ROOT / 'swarm/M140/lane/runs'
zs = [np.array([float(v) for v in p['z']]) for p in json.load(open(L / 'zj_seed1_mp_J3.json'))]
zs += [zsym.embed(np.array([float(v) for v in p['y']]))[0] for f in ('sym4_all_mp.json', 'sym4_new_mp.json') for p in json.load(open(L / f))]
worst = 0
for z, r in zip(zs, res):
    F, dg = zj.residuals(z[None], 3, full=True)
    xi, l, m0, m1, m2, m3 = dg['Phi0'][0]
    lane = np.array([xi, m0, m1, m2, m3, l])
    mine = np.array([complex(c.replace(' ', '')) if isinstance(c, str) else c for c in r['cstar']]).real
    rel = np.abs(lane - mine) / np.maximum(1, np.abs(mine))
    worst = max(worst, rel.max())
    print('%-45s max rel. difference %.1e' % (r['label'], rel.max()))
print('worst %.1e' % worst)
