"""M36 e4: polynomial relations among the second-jet parameters (P, T, u11, u12, u21) on sampled points of the new
component (image V' in parameter space).  For each degree d and each parity class under the two normal-form symmetries
(sigma: P, u11 odd;  rho: T, u12, u21 odd) the numerical null space of the Vandermonde matrix is computed.
usage: e4_interp.py samples.npz [dmax=5] [tol=1e-8]"""
import jetsys  # noqa
import sys, itertools
import numpy as np
dat = np.load(sys.argv[1])
Q = dat['Q'].real
dmax = int(sys.argv[2]) if len(sys.argv) > 2 else 5
tol = float(sys.argv[3]) if len(sys.argv) > 3 else 1e-8
N = len(Q)
names = ['P', 'T', 'u11', 'u12', 'u21']
print('%d sample points; parameter ranges: %s' % (N, ' '.join('%s[%.2f,%.2f]' % (n, Q[:, i].min(), Q[:, i].max()) for i, n in enumerate(names))))
scale = np.abs(Q).mean(axis=0)
Qs = Q / scale
for d in range(1, dmax + 1):
    exps = [e for e in itertools.product(range(d + 1), repeat=5) if sum(e) <= d]
    for cls in itertools.product((0, 1), repeat=2):
        ex = [e for e in exps if (e[0] + e[2]) % 2 == cls[0] and (e[1] + e[3] + e[4]) % 2 == cls[1]]
        if not ex:
            continue
        if len(ex) >= N:
            print('degree %d class %s: %d monomials >= %d samples: skipped' % (d, cls, len(ex), N)); continue
        V = np.stack([np.prod(Qs ** np.array(e)[None, :], axis=1) for e in ex], axis=1)
        V = V / np.linalg.norm(V, axis=0)[None, :]
        sv = np.linalg.svd(V, compute_uv=False)
        nul = int((sv < tol * sv[0]).sum())
        print('degree %d class %s: %4d monomials, null space %d, smallest sv/s0: %s' % (d, cls, len(ex), nul, ' '.join('%.1e' % (v / sv[0]) for v in sv[-3:])))
