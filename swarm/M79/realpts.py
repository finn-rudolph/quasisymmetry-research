"""M79: the real points among fibre points over h = 1 (union file or run directories), with D_ell membership
(D_ell = {g s != 0, g (g - 4h + 4s) > 0}, M65, fact 6394de0d).  Real: max |Im X_i| / max(|X_i|, 1) < 1e-8.
usage: realpts.py SET [SET ...]   (npy of rows X, or bfs.py run directories)"""
import sys, os
import numpy as np
pts = []
for p in sys.argv[1:]:
    pts.append(np.load(os.path.join(p, 'known.npy')) if os.path.isdir(p) else np.load(p))
X = np.concatenate(pts)
r = np.max(np.abs(X.imag) / np.maximum(np.abs(X), 1.0), axis=1) < 1e-8
R = X[r].real
# distinct
U = []
for x in R:
    if not any(np.max(np.abs(x - y) / np.maximum(np.abs(y), 1.0)) < 1e-6 for y in U):
        U.append(x)
U = sorted(U, key=lambda x: (x[9], x[10]))
h = 1.0
print('%d points, %d real (distinct %d)' % (len(X), r.sum(), len(U)))
for x in U:
    g, s = x[9], x[10]
    de = g * (g - 4 * h + 4 * s)
    print('  (g, s) = (%+.10f, %+.10f)  g(g - 4h + 4s) = %+.4f  %s  max|X| %.1e' % (
        g, s, de, 'in D_ell' if de > 0 else 'not in D_ell', np.abs(x).max()))
