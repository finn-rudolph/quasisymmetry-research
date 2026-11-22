# Last updated 2026-11-22 01:53 by M66 (Claude Fable 5.2)
"""M66 b3: do M36's real jets of Y' connect to the invariant family?  Homotopy (P, u11) -> s (P, u11), s: 1 -> 0.

Float64, M36's tools.  From a real non-invariant stage-9 jet X0 (row of an npz of M36's format) follow the curve of
real stage-9 jets with (P, u11) = s (P0, u110) (two of the three dimensions of the component are fixed), s decreasing
geometrically, Gauss-Newton on all stage-9 equations at each step from the previous point.  At s -> 0 the 2-jet is of
symmetric type; if in addition the odd part of the 6-jet tends to 0 like s, the limit is an invariant jet, i.e. a point
of H = {det M = 0} (elsewhere the stage-9 scheme is the invariant family).  Reports the end point: odd part,
2-jet, |S|, W0, nullity, the 12th smallest singular value of the odd block.
usage: swarm/sw run M66 swarm/M66/b3_homotopy.py file.npz index [rate] [smin]
"""
import sys
sys.path.insert(0, 'swarm/M36')
import jetsys  # noqa
import numpy as np
from jetlib import Solver

path, K = sys.argv[1], int(sys.argv[2])
rate = float(sys.argv[3]) if len(sys.argv) > 3 else 0.9
smin = float(sys.argv[4]) if len(sys.argv) > 4 else 1e-7
X = np.load(path)['X'][K].real.copy()
sv = Solver(9, 'k')
odd = sv.odd
low = (sv.lev <= 6) & (sv.lev >= 2)
freemask = np.zeros(sv.S.n, bool)
freemask[sv.free] = True


def oddpart(X):
    lam = sv.dilation(X)
    y = X * lam ** (-(sv.lev - 1.0))
    return float(np.sqrt(np.sum(y[odd & low] ** 2) / np.sum(y[low] ** 2)))


def s_odd(X):
    J = sv.jac(X)
    oddrow = np.abs(J[:, odd & freemask]).sum(axis=1) > np.abs(J[:, (~odd) & freemask]).sum(axis=1)
    oc = np.nonzero(odd & freemask)[0]
    orow = np.nonzero(oddrow)[0]
    lam = sv.dilation(X)
    A = lam ** (-(sv.rlev_ext[orow] - 1.0))[:, None] * J[np.ix_(orow, oc)] * lam ** (sv.lev[oc] - 1.0)[None, :]
    s = np.linalg.svd(A, compute_uv=False)
    s = np.concatenate([s, np.zeros(max(0, len(oc) - len(s)))])
    return s[-12] / s[0], s[-13] / s[0]


def setpar(X, P, u11):
    X = X.copy()
    X[sv.S.ic[(0, 2, 0)]] = P / 2
    X[sv.S.ic[(2, 0, 0)]] = -P / 2
    X[sv.S.iu[0][(1, 0, 0)]] = u11
    X[sv.S.iu[1][(0, 1, 0)]] = -u11
    return X


q = sv.second_jet(X)
P0, u0 = q['P'], q['u11']
print('start %s[%d]: odd part %.3e, P %+.4f u11 %+.4f T %+.4f u12 %+.4f u21 %+.4f, s2 %+.3f, W0 %+.3f'
      % (path.split('/')[-1], K, oddpart(X), P0, u0, q['T'], q['u12'], q['u21'], q['s2'], q['W0']), flush=True)
s = 1.0
r = rate
nfail = 0
hist = []
Xprev = None
sprev = None
while s > smin:
    sn = s * r
    Xn = setpar(X, sn * P0, sn * u0)
    if Xprev is not None:                         # secant predictor in s for the other coordinates
        pred = X + (X - Xprev) * (sn - s) / (s - sprev)
        Xn = setpar(pred, sn * P0, sn * u0)
    svp = Solver(9, 'k', fixpar={'P': float(sn * P0), 'u11': float(sn * u0)})
    Xn, f, it, st = svp.gn_stage(Xn, 9, maxit=150, tol=1e-11)
    good = f < 1e-8 and np.isfinite(f) and np.abs(Xn).max() < 1e8
    if good:
        Xn = svp.polish(Xn, 2)
        jump = np.linalg.norm((Xn - X)[low]) / np.linalg.norm(X[low])
        good = jump < 0.5
    if not good:
        r = 1 - (1 - r) / 2
        nfail += 1
        if 1 - r < 1e-5:
            print('   step size exhausted at s = %.3e (fold or singular point of the curve)' % s)
            break
        continue
    Xprev, sprev = X, s
    X, s = Xn, sn
    r = max(rate, 1 - (1 - r) * 1.5)
    hist.append((s, oddpart(X)))
    if len(hist) % 12 == 0:
        q = sv.second_jet(X)
        print('   s %.3e: odd part %.3e (ratio to s %.3f), T %+.4f u12 %+.4f u21 %+.4f, s2 %+.3f, W0 %+.3f, max|X| %.1e'
              % (s, hist[-1][1], hist[-1][1] / s, q['T'], q['u12'], q['u21'], q['s2'], q['W0'], np.abs(X).max()),
              flush=True)
q = sv.second_jet(X)
S = np.hypot(q['u11'], q['s2'])
null, N, gap = sv.tangent(X)
s12, s13 = s_odd(X)
op = oddpart(X)
print('end: s %.2e, odd part %.3e, P %+.2e u11 %+.2e T %+.5f u12 %+.5f u21 %+.5f, |S| %.4f, W0 %+.4f, nullity %d '
      '(gap %.0e), odd block s12 %.2e s13 %.2e, residual %.1e, max|X| %.1e, %d step halvings'
      % (s, op, q['P'], q['u11'], q['T'], q['u12'], q['u21'], S, q['W0'], null, gap, s12, s13,
         np.linalg.norm(sv.res(X)), np.abs(X).max(), nfail))
# pitchfork scaling: odd part proportional to s over the last decade of the path
ratios = [o / ss for ss, o in hist if ss <= 10 * s]
lin = len(ratios) >= 5 and max(ratios) / max(min(ratios), 1e-300) < 1.25
if s <= 0.05 and lin and op < 0.05 and S > 1e-3 and abs(q['W0']) > 1e-3 and s12 < 1e-2 * s13:
    v = ('approaches an INVARIANT jet with strain and W0 != 0, a point of H: odd part = %.3f s down to s = %.1e, '
         'odd-block s12/s13 = %.1e' % (ratios[-1], s, s12 / s13))
elif s <= smin * 1.01 and S > 1e-3:
    v = 'reached a NON-invariant jet over a symmetric-type 2-jet (odd part %.2e)' % op
elif s <= smin * 1.01:
    v = 'reached the symmetric type at S = 0'
else:
    v = 'did not reach the symmetric type (stopped at s = %.2e; odd part / s over the last decade: %s)' % (
        s, ' '.join('%.3f' % x for x in ratios[-4:]))
print('VERDICT: ' + v)
np.savez_compressed('swarm/M66/runs/b3_end_%s_%d.npz' % (path.split('/')[-1].replace('.npz', ''), K), X=np.array([X]))
