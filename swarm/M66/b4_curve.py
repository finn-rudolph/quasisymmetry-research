# Last updated 2026-11-22 02:06 by M66 (Claude Fable 5.2)
"""M66 b4: follow a real curve on Y' through folds and see whether it reaches the invariant family.

Float64, M36's tools.  Curve: stage-9 jets with (P, u11) proportional to the start values (P0, u110) and T + u12
fixed (W0 = -4 (T + u12) fixed, so the curve cannot drift to W0 = 0): two linear conditions on the 2-jet, a curve on
the 3-fold.  Tangent continuation (null vector of the constrained Jacobian with non-zero 2-jet part, orientation by
continuity), Gauss-Newton corrector; this passes turning points of s = P/P0.  Stops when |s| < smin (symmetric type
reached), when the strain vanishes, when the curve closes up, or after maxsteps.  Prints s, the odd part of the 6-jet
and the 2-jet along the way.
usage: swarm/sw run M66 swarm/M66/b4_curve.py file.npz index [maxsteps] [h] [sign]
"""
import sys
sys.path.insert(0, 'swarm/M36')
import jetsys  # noqa
import numpy as np
from jetlib import Solver, PARNAMES

path, K = sys.argv[1], int(sys.argv[2])
maxsteps = int(sys.argv[3]) if len(sys.argv) > 3 else 300
h = float(sys.argv[4]) if len(sys.argv) > 4 else 0.05
sign0 = float(sys.argv[5]) if len(sys.argv) > 5 else 1.0
X = np.load(path)['X'][K].real.copy()
sv0 = Solver(9, 'k')
q = sv0.second_jet(X)
P0, u0 = q['P'], q['u11']
big = 'P' if abs(P0) >= abs(u0) else 'u11'
sv = Solver(9, 'k', lincon=[({'P': u0, 'u11': -P0}, 0.0), ({'T': 1.0, 'u12': 1.0}, q['T'] + q['u12'])])
odd = sv0.odd
low = (sv0.lev <= 6) & (sv0.lev >= 2)
fidx = {int(i): j for j, i in enumerate(sv.free)}
prow = [fidx[sv.par_idx[nm]] for nm in PARNAMES]


def oddpart(X):
    lam = sv0.dilation(X)
    y = X * lam ** (-(sv0.lev - 1.0))
    return float(np.sqrt(np.sum(y[odd & low] ** 2) / np.sum(y[low] ** 2)))


def sval(X):
    qq = sv0.second_jet(X)
    return qq[big] / (P0 if big == 'P' else u0), qq


def direction(X, prev):
    """unit tangent of the curve (in scaled coordinates), fibre directions removed: the null vector whose 2-jet part
    is non-zero, chosen of minimal norm; orientation by continuity with prev (2-jet part)"""
    null, N, gap = sv.tangent(X)
    Pm = N[prow]                                   # 5 x null
    U, s, Vt = np.linalg.svd(Pm, full_matrices=False)
    if s[0] < 1e-12:
        return None, None, null
    c = Vt[0] / s[0]                               # min-norm combination with unit 2-jet displacement U[:, 0]
    v = N @ c
    dq = Pm @ c
    if prev is not None and np.dot(dq, prev) < 0:
        v, dq = -v, -dq
    return v, dq / np.linalg.norm(dq), null


s, qq = sval(X)
print('start %s[%d]: s 1, odd part %.3e, P %+.4f u11 %+.4f T %+.4f u12 %+.4f u21 %+.4f, s2 %+.3f, W0 %+.3f; curve: '
      '(P, u11) || (%.3f, %.3f), T + u12 = %.4f' % (path.split('/')[-1], K, oddpart(X), P0, u0, qq['T'], qq['u12'],
                                                  qq['u21'], qq['s2'], qq['W0'], P0, u0, qq['T'] + qq['u12']),
      flush=True)
v, dq, null = direction(X, None)
# initial orientation: decreasing |s|
ib = PARNAMES.index(big)
if dq[ib] * (P0 if big == 'P' else u0) * sign0 > 0:
    v, dq = -v, -dq
prev = dq
hh = h
smin_seen = 1.0
verdict = 'maxsteps'
X0 = X.copy()
for it in range(maxsteps):
    ok = False
    while hh > 1e-5:
        Xn = X.copy()
        Xn[sv.free] += hh * v
        Xn, f, k, st = sv.gn_stage(Xn, 9, maxit=80, tol=1e-11)
        if f < 3e-8 and np.isfinite(f) and np.abs(Xn).max() < 1e8:
            jump = np.linalg.norm((Xn - X)[low]) / np.linalg.norm(X[low])
            if jump < 0.3:
                ok = True
                break
        hh *= 0.5
    if not ok:
        verdict = 'stuck (no corrector convergence)'
        break
    X = sv.polish(Xn, 1)
    hh = min(h, hh * 1.4)
    s, qq = sval(X)
    smin_seen = min(smin_seen, abs(s))
    op = oddpart(X)
    S = np.hypot(qq['u11'], qq['s2'])
    if it % 15 == 0:
        print('   step %3d: s %+.4f, odd part %.3e, P %+.4f u11 %+.4f T %+.4f u12 %+.4f u21 %+.4f, |S| %.3f, max|X| %.1e'
              % (it, s, op, qq['P'], qq['u11'], qq['T'], qq['u12'], qq['u21'], S, np.abs(X).max()), flush=True)
    if abs(s) < 2e-3:
        verdict = 'symmetric type reached'
        break
    if S < 1e-3:
        verdict = 'strain -> 0'
        break
    if it > 20 and np.linalg.norm((X - X0)[low]) / np.linalg.norm(X0[low]) < 0.02:
        verdict = 'curve closed up'
        break
    v, dq, null = direction(X, prev)
    if v is None:
        verdict = 'tangent lost'
        break
    prev = dq
s, qq = sval(X)
op = oddpart(X)
S = np.hypot(qq['u11'], qq['s2'])
null, N, gap = sv0.tangent(X)
print('end (%s) after %d steps: s %+.2e (min |s| seen %.2e), odd part %.3e, P %+.2e u11 %+.2e T %+.5f u12 %+.5f u21 %+.5f, '
      '|S| %.4f, W0 %+.4f, nullity %d (gap %.0e), residual %.1e, max|X| %.1e'
      % (verdict, it + 1, s, smin_seen, op, qq['P'], qq['u11'], qq['T'], qq['u12'], qq['u21'], S, qq['W0'], null, gap,
         np.linalg.norm(sv0.res(X)), np.abs(X).max()))
if verdict == 'symmetric type reached':
    print('VERDICT: %s' % ('the curve reaches the INVARIANT family at a jet with strain (odd part / |s| = %.3f): a point '
                           'of H' % (op / max(abs(s), 1e-300)) if op < 0.05 and S > 1e-3 else
                           'the curve reaches a NON-invariant jet over a symmetric-type 2-jet (odd part %.2e)' % op))
else:
    print('VERDICT: undecided (%s)' % verdict)
np.savez_compressed('swarm/M66/runs/b4_end_%s_%d.npz' % (path.split('/')[-1].replace('.npz', ''), K), X=np.array([X]))
