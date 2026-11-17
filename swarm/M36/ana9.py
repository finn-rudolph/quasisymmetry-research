"""M36 ana9: analysis of stage-L jets found by search9.py (npz with X): scaled SVD of the Jacobian (nullity = local
dimension of the solution set in normal form), rank of the projection of the null space to the second-jet parameters
(local dimension of the image in parameter space), level profile.
usage: ana9.py file.npz [index ...] [--L 9]"""
import sys
import numpy as np
from jetsys import JetSys
args = [a for a in sys.argv[1:] if not a.startswith('--')]
L = 9
if '--L' in sys.argv:
    L = int(sys.argv[sys.argv.index('--L') + 1]); args = [a for a in args if a != str(L)] if False else args
dat = np.load(args[0])
Xs = dat['X']
idxs = [int(a) for a in args[1:] if a.lstrip('-').isdigit()] or list(range(len(Xs)))
L = int(round((Xs.shape[1] and 0) or L))
S = JetSys(L)
assert S.n == Xs.shape[1], (S.n, Xs.shape)
lev, rlev = S.collev, S.rowlev
fix = S.fixed_mask('k'); free = np.nonzero(~fix)[0]
pari = {'P': S.ic[(0, 2, 0)], 'T': S.ic[(1, 1, 0)], 'u11': S.iu[0][(1, 0, 0)], 'u12': S.iu[0][(0, 1, 0)], 'u21': S.iu[1][(1, 0, 0)]}
for ix in idxs:
    X = Xs[ix].copy()
    # polish
    for _ in range(4):
        r = S.residual(X); J = S.jacobian(X)[:, free]
        d, *_ = np.linalg.lstsq(J, -r, rcond=1e-12)
        Xn = X.copy(); Xn[free] += d
        if np.linalg.norm(S.residual(Xn)) < np.linalg.norm(r):
            X = Xn
    r = S.residual(X)
    prof = [np.abs(X[lev == n]).max() for n in range(2, L + 1)]
    # dilation scaling: choose lam so that the level profile is flat-ish: X_n ~ lam^(n-1)
    lam = np.exp(np.polyfit(np.arange(2, L + 1) - 1, np.log(np.array(prof) + 1e-300), 1)[0])
    dc = lam ** (-(lev[free] - 1.0)); dr = lam ** (-(rlev - 1.0))
    J = S.jacobian(X)[:, free]
    Js = (J * (1 / dc)[None, :]) * dr[:, None] if False else (dr[:, None] * J * (lam ** (lev[free] - 1.0))[None, :])
    U, sv, Vh = np.linalg.svd(Js)
    sv = np.concatenate([sv, np.zeros(len(free) - len(sv))])
    ratios = sv[:-1] / np.maximum(sv[1:], 1e-300)
    tail = sv[-45:] / sv[0]
    # numerical rank: singular values below 1e-11 * sv[0] count as zero
    k0 = int((sv > 1e-11 * sv[0]).sum()) - 1
    null = len(sv) - (k0 + 1)
    N = (Vh[k0 + 1:].conj().T) * (lam ** (lev[free] - 1.0))[:, None]     # null space in original coordinates
    fidx = {int(i): j for j, i in enumerate(free)}
    Pm = np.array([N[fidx[pari[nm]]] for nm in pari])
    svp = np.linalg.svd(Pm, compute_uv=False)
    P, T, u11, u12, u21, k = S.second_jet(X)
    print('sol %d: |R| %.1e  (P,T,u11,u12,u21) = (%.5f, %.5f, %.5f, %.5f, %.5f)  W0 %.4f  lam %.2f' % (ix, np.linalg.norm(r), P, T, u11, u12, u21, -8 * T + 8 * X[S.ic[(0, 1, 2)]], lam))
    print('   level profile max|X_n|: ' + ' '.join('%.1e' % v for v in prof))
    print('   nullity %d (gap %.1e between sv %.1e and %.1e); next ratios %s' % (null, ratios[k0], sv[k0] / sv[0], sv[k0 + 1] / sv[0], ' '.join('%.1f' % v for v in ratios[k0 - 4:k0])))
    print('   sv of d(params) on the null space: ' + ' '.join('%.1e' % v for v in svp))
