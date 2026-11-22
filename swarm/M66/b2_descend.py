# Last updated 2026-11-22 01:46 by M66 (Claude Fable 5.2)
"""M66 b2: do M36's real jets of Y' connect to the invariant family?  Descent of the odd part along Y'.

Float64, M36's tools.  From a real non-invariant stage-9 jet (a row of an npz of M36's format) walk on the stage-9
variety (all five 2-jet parameters free) in the tangent direction of steepest descent of
    phi = |odd part of the 6-jet|^2 / |6-jet|^2          (dilation-scaled coordinates; odd under the half-turn),
Gauss-Newton back after every step.  phi -> 0 with S != 0 means: the walk has reached an invariant jet, necessarily a
point of H (the stage-9 scheme is the invariant family near every other invariant jet).  At the end: phi, the 2-jet,
|S|, W0, nullity, and the 12th smallest singular value of the odd block (0 on H).
usage: swarm/sw run M66 swarm/M66/b2_descend.py file.npz index [maxsteps] [h]
"""
import sys
sys.path.insert(0, 'swarm/M36')
import jetsys  # noqa
import numpy as np
from jetlib import Solver

path, K = sys.argv[1], int(sys.argv[2])
maxsteps = int(sys.argv[3]) if len(sys.argv) > 3 else 200
h = float(sys.argv[4]) if len(sys.argv) > 4 else 0.1
X = np.load(path)['X'][K].real.copy()
sv = Solver(9, 'k')
odd = sv.odd
low = sv.lev <= 6
freemask = np.zeros(sv.S.n, bool)
freemask[sv.free] = True


def phi_grad(X):
    lam = sv.dilation(X)
    w = lam ** (-(sv.lev - 1.0))
    y = X * w
    num = np.sum(y[odd & low] ** 2)
    den = np.sum(y[low & (sv.lev >= 2)] ** 2)
    g = np.zeros_like(X)
    g[odd & low] = 2 * y[odd & low] * w[odd & low] / den
    g[low & (sv.lev >= 2)] -= 2 * num / den ** 2 * y[low & (sv.lev >= 2)] * w[low & (sv.lev >= 2)]
    return num / den, g[sv.free], lam


def s_odd(X):
    """12th smallest singular value of the scaled odd block, relative (meaningful at invariant jets only)"""
    J = sv.jac(X)
    oddrow = np.abs(J[:, odd & freemask]).sum(axis=1) > np.abs(J[:, (~odd) & freemask]).sum(axis=1)
    oc = np.nonzero(odd & freemask)[0]
    orow = np.nonzero(oddrow)[0]
    lam = sv.dilation(X)
    A = lam ** (-(sv.rlev_ext[orow] - 1.0))[:, None] * J[np.ix_(orow, oc)] * lam ** (sv.lev[oc] - 1.0)[None, :]
    s = np.linalg.svd(A, compute_uv=False)
    s = np.concatenate([s, np.zeros(max(0, len(oc) - len(s)))])
    return s[-12] / s[0], s[-13] / s[0]


def info(X):
    q = sv.second_jet(X)
    S = np.hypot(q['u11'], q['s2'])
    return q, S


f0, g, lam = phi_grad(X)
q, S = info(X)
print('start %s[%d]: phi %.3e, P %+.4f u11 %+.4f T %+.4f u12 %+.4f u21 %+.4f, |S| %.3f, W0 %+.3f, residual %.1e'
      % (path.split('/')[-1], K, f0, q['P'], q['u11'], q['T'], q['u12'], q['u21'], S, q['W0'], np.linalg.norm(sv.res(X))),
      flush=True)
hh = h
for it in range(maxsteps):
    f0, g, lam = phi_grad(X)
    if f0 < 1e-16:
        break
    null, N, gap = sv.tangent(X)
    cs = lam ** (sv.lev[sv.free] - 1.0)
    V = N / cs[:, None]                      # orthonormal in scaled coordinates
    d = -V @ (V.T @ (cs * g))
    nd = np.linalg.norm(d)
    if nd < 1e-14:
        print('   projected gradient vanishes: local minimum of phi on the variety')
        break
    ok = False
    while hh > 1e-6:
        Xn = X.copy()
        # Newton-like step length: phi is ~quadratic near the invariant family; cap the scaled step by hh
        step = min(hh, 0.7 * f0 / max(nd ** 2, 1e-300) * nd) / nd
        Xn[sv.free] += step * cs * d
        Xn, f, k, st = sv.gn_stage(Xn, 9, maxit=15)
        if f < 1e-10 and np.abs(Xn).max() < 1e8:
            Xn = sv.polish(Xn, 2)
            f1 = phi_grad(Xn)[0]
            if f1 < f0:
                ok = True
                break
        hh *= 0.5
    if not ok:
        print('   no descent step found (h < 1e-6)')
        break
    X = Xn
    hh = min(h, hh * 1.6)
    if it % 10 == 0 or f1 < 1e-12:
        q, S = info(X)
        print('   step %3d: phi %.3e, P %+.4f u11 %+.4f T %+.4f u12 %+.4f u21 %+.4f, |S| %.3f, W0 %+.3f, nullity %d'
              % (it, f1, q['P'], q['u11'], q['T'], q['u12'], q['u21'], S, q['W0'], null), flush=True)
    if S < 1e-4 or abs(q['W0']) < 1e-5:
        print('   left the scope (S or W0 -> 0)')
        break
# endgame: near the invariant family the branch is a pitchfork (odd part ~ t, even shift ~ t^2) and the descent
# stalls; pin the larger of P, u11 and shrink it by factors of 3 (Gauss-Newton with that parameter held)
f0 = phi_grad(X)[0]
if 1e-14 < f0 < 1e-3:
    q, S = info(X)
    pin = 'P' if abs(q['P']) >= abs(q['u11']) else 'u11'
    val = q[pin]
    for k in range(14):
        val /= 3.0
        Xn = X.copy()
        if pin == 'P':
            Xn[sv.S.ic[(0, 2, 0)]] = val / 2
            Xn[sv.S.ic[(2, 0, 0)]] = -val / 2
        else:
            Xn[sv.S.iu[0][(1, 0, 0)]] = val
            Xn[sv.S.iu[1][(0, 1, 0)]] = -val
        svp = Solver(9, 'k', fixpar={pin: float(val)})
        Xn, f, kk, st = svp.gn_stage(Xn, 9, maxit=120, tol=1e-11)
        if not (f < 1e-8):
            print('   endgame: Gauss-Newton failed at %s = %.2e (f = %.1e)' % (pin, val, f))
            break
        X = svp.polish(Xn, 2)
        f1 = phi_grad(X)[0]
        print('   endgame: %s = %+.2e: phi %.3e' % (pin, val, f1), flush=True)
f0 = phi_grad(X)[0]
q, S = info(X)
null, N, gap = sv.tangent(X)
s12, s13 = s_odd(X)
print('end: phi %.3e, P %+.2e u11 %+.2e T %+.5f u12 %+.5f u21 %+.5f, |S| %.4f, W0 %+.4f, nullity %d (gap %.0e), '
      'odd block s12 %.2e s13 %.2e, residual %.1e, max|X| %.1e'
      % (f0, q['P'], q['u11'], q['T'], q['u12'], q['u21'], S, q['W0'], null, gap, s12, s13, np.linalg.norm(sv.res(X)),
         np.abs(X).max()))
print('VERDICT: %s' % ('reached the invariant family at a jet with strain (a point of H; odd part and odd-block singular value small)' if f0 < 1e-5 and S > 1e-3 and s12 < 1e-3 * s13 else
                       'did not reach the invariant family'))
