"""Nonlinear test near the translation-invariant family point (M14), floats.

x0 = float jets of the family point (zjetf).  For random perturbations x0 + eps r, LM converges to a point x* of the
truncated variety W_M; we then measure on low-order jets (levels <= Lt) the smallest singular value of the six
Killing images L_eta n* (eta in e(3)), relative to the largest: ~0 means n* still has a Killing symmetry.
Also |x* - x0| on levels <= Lt.
usage: contin.py M Lt eps ntrials
"""
import sys
import numpy as np
import tjf
from zjetf import zjetf

M = int(sys.argv[1]) if len(sys.argv) > 1 else 9
Lt = int(sys.argv[2]) if len(sys.argv) > 2 else 4
eps = float(sys.argv[3]) if len(sys.argv) > 3 else 1e-2
ntr = int(sys.argv[4]) if len(sys.argv) > 4 else 3
lay = tjf.Layout(M)
N = lay.N
U, Nn = zjetf(N)
x0 = lay.from_arrays(U, Nn)
print('M', M, 'base residual', np.abs(tjf.residual(lay, x0)).max(), flush=True)
lev = np.array([(sum(m) - 1 if w == 'u' else sum(m)) for (w, c, m) in lay.cols])
low = lev <= Lt
E = np.eye(3, dtype=int)


def killing_sv(x):
    u, n = lay.to_arrays(x)
    mk = lay.mask
    xs = [np.zeros((N + 1,) * 3) for _ in range(3)]
    for i in range(3):
        xs[i][tuple(E[i])] = 1.0
    rows = []
    for t in range(6):
        a = np.zeros(3)
        w = np.zeros(3)
        (a if t < 3 else w)[t % 3] = 1
        eta = [a[i] + w[(i + 1) % 3] * xs[(i + 2) % 3] - w[(i + 2) % 3] * xs[(i + 1) % 3] for i in range(3)]
        vec = []
        for i in range(3):
            s = sum(tjf.mul(eta[j], tjf.dif(n[i], j), mk) for j in range(3))
            s = s - (w[(i + 1) % 3] * n[(i + 2) % 3] - w[(i + 2) % 3] * n[(i + 1) % 3])
            vec.append(s[lay.deg <= Lt - 1])
        rows.append(np.concatenate(vec))
    sv = np.linalg.svd(np.array(rows), compute_uv=False)
    return sv / sv[0]


print('base Killing sv (n, levels<=%d):' % (Lt - 1), np.array2string(killing_sv(x0), precision=2), flush=True)
rng = np.random.default_rng(1)
for tr in range(ntr):
    r = rng.standard_normal(len(x0))
    r *= np.abs(x0).max() / np.linalg.norm(r)
    x = x0 + eps * r
    f = tjf.residual(lay, x)
    lam = 1e-6
    for it in range(40):
        J = tjf.jacobian(lay, x)
        A = np.vstack([J, np.sqrt(lam) * np.eye(len(x))])
        d = np.linalg.lstsq(A, np.concatenate([-f, np.zeros(len(x))]), rcond=None)[0]
        fn = tjf.residual(lay, x + d)
        if np.linalg.norm(fn) < np.linalg.norm(f):
            x, f = x + d, fn
            lam = max(lam / 10, 1e-14)
        else:
            lam *= 10
        if np.linalg.norm(f) < 1e-12:
            break
    sv = killing_sv(x)
    print(f'trial {tr}: |F| {np.linalg.norm(f):.1e} after {it+1} it; |x*-x0|_low {np.linalg.norm((x - x0)[low]):.2e}; '
          f'Killing sv {np.array2string(sv, precision=2)}', flush=True)
