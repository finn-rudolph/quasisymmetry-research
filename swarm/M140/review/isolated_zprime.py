"""M140 referee: are the real Z_4^sigma points isolated in Z'_4 (the 16 equations D^j Phi = 0, j <= 4, WITHOUT Dk)
as well as in Z_4 (17 equations)? Singular values of the scaled Jacobians (central differences, lane's float
engine via the review copy). If the 16 x 14 Jacobian has rank 14, Z'_4 has no curve through the point (in particular
no branch with Dk != 0)."""
import json, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent / 'copy'))
import zj, zsym

ROOT = Path(__file__).resolve().parents[3]
pts = json.load(open(ROOT / 'swarm/M140/lane/runs/sym4_all_mp.json')) + json.load(open(ROOT / 'swarm/M140/lane/runs/sym4_new_mp.json'))
for i, p in enumerate(pts):
    y = np.array([float(v) for v in p['y']])
    z = zsym.embed(y)[0]
    n = 14
    h = 1e-6 * np.maximum(1, np.abs(z))
    Zp = np.repeat(z[None], n, 0) + np.diag(h)
    Zm = np.repeat(z[None], n, 0) - np.diag(h)
    Jm = ((zj.residuals(Zp, 4) - zj.residuals(Zm, 4)) / (2 * h[:, None])).T      # (17, 14); row 0 is Dk
    rn = np.linalg.norm(Jm, axis=1)
    Js = Jm / rn[:, None]
    s17 = np.linalg.svd(Js, compute_uv=False)
    s16 = np.linalg.svd(Js[1:], compute_uv=False)
    anti = [1, 2, 5, 6, 10, 12]
    auto = ~zsym.eq_mask(4)
    auto16 = auto.copy(); auto16[0] = False
    sa = np.linalg.svd(Js[np.ix_(auto16, anti)], compute_uv=False)
    print('point %d (D2k %s): Z_4 17x14 smallest sv %.2e, second %.2e | Z\'_4 16x14 smallest sv %.2e, second %.2e | '
          'auto rows without Dk (8) x antisym cols (6): smallest sv %.2e' % (i, p['D2k'][:10], s17[-1], s17[-2], s16[-1], s16[-2], sa[-1]), flush=True)
