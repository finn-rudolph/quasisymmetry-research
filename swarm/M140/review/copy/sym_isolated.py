"""Is the symmetric Z_4 point isolated in the full Z_4 (17 equations, 14 unknowns)? Singular values of the scaled
17 x 14 Jacobian (central differences) at the 40-digit point; the symmetric (8) and antisymmetric (6) blocks."""
import json, sys
import numpy as np
import zj, zsym

r = json.load(open(sys.argv[1]))
for p in r:
    y = np.array([float(v) for v in p['y']])
    z = zsym.embed(y)[0]
    n = 14
    h = 1e-6 * np.maximum(1, np.abs(z))
    Zp = np.repeat(z[None], n, 0) + np.diag(h)
    Zm = np.repeat(z[None], n, 0) - np.diag(h)
    F0 = zj.residuals(z[None], 4)[0]
    Jm = ((zj.residuals(Zp, 4) - zj.residuals(Zm, 4)) / (2 * h[:, None])).T      # (17, 14)
    rn = np.linalg.norm(Jm, axis=1)
    Js = Jm / rn[:, None]
    print('point %d: |F| max %.1e' % (p['i'], np.abs(F0 / rn).max()))
    print('  full 17x14 singular values', np.array2string(np.linalg.svd(Js, compute_uv=False), precision=2))
    anti = [1, 2, 5, 6, 10, 12]
    auto = ~zsym.eq_mask(4)
    print('  auto rows (%d) x antisymmetric columns (6):' % auto.sum(),
          np.array2string(np.linalg.svd(Js[np.ix_(auto, anti)], compute_uv=False), precision=2))
    print('  auto rows x symmetric columns max |entry| %.1e; symmetric rows x antisymmetric columns max %.1e' % (
        np.abs(Js[np.ix_(auto, zsym.SYMIDX)]).max(), np.abs(Js[np.ix_(~auto, anti)]).max()))
