import jetsys, sys
import numpy as np
sys.path.insert(0, 'swarm/M36')
from jetlib import Solver
sv = Solver(10, 'W')
Xs = np.load('swarm/M36/runs/s10W_seed11.npz')['X']
X = Xs[1].copy()
kidx = sv.par_idx['k']
for rnd in range(3):
    for _ in range(10):
        r = sv.res(X); J = sv.jac(X)[:, sv.free]
        d, *_ = np.linalg.lstsq(J, -r, rcond=1e-13)
        Xn = X.copy(); Xn[sv.free] += d
        if np.linalg.norm(sv.res(Xn)) < np.linalg.norm(r):
            X = Xn
        else:
            break
    q = sv.second_jet(X)
    print('polish round %d: |R| %.2e  k %.6e  W0 %.3e  u11 %.5f s2 %.5f P %.5f T %.5f' % (rnd, np.linalg.norm(sv.res(X)), q['k'], q['W0'], q['u11'], q['s2'], q['P'], q['T']))
lam = sv.dilation(X)
cs = lam ** (sv.lev[sv.free] - 1.0); rs = lam ** (-(sv.rlev_ext - 1.0))
Js = rs[:, None] * sv.jac(X)[:, sv.free] * cs[None, :]
U, s, Vh = np.linalg.svd(Js)
s = np.concatenate([s, np.zeros(len(sv.free) - len(s))])
print('lam %.3f; last 45 singular values / s0:' % lam)
print(' '.join('%.0e' % v for v in s[-45:] / s[0]))
prof = [np.abs(X[sv.lev == n]).max() for n in range(2, 11)]
print('level profile:', ' '.join('%.1e' % v for v in prof))
# does the approximate null space move k?
fidx = {int(i): j for j, i in enumerate(sv.free)}
for nn in (31, 34, 37):
    N = Vh[len(s) - nn:].conj().T * cs[:, None]
    print('nullity %d: |dk| on the null space = %.2e' % (nn, np.linalg.norm(N[fidx[kidx]])))
