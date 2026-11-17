"""M36 e5: the stage-10 extension defect on the stage-9 variety.
With the levels <= 6 of a jet frozen, the equations of levels 7..10 are LINEAR in the unknowns of levels 7..10 (no
product of two unknowns of level >= 7 occurs below level 13).  So "the 6-jet of J is the 6-jet of a stage-10 jet" is
the consistency of a linear system M x + b = 0, and
    rho_10(J) = min_x |M x + b| / |b|     (rows weighted by the dilation weights of J)
vanishes iff it is.  rho_9 (levels 7..9 only) is the same test for stage 9 and must be ~ 1e-13 on stage-9 jets (check).
The script walks on the real stage-9 variety from given start jets and prints rho_9, rho_10 and the second jet.
usage: e5_defect.py file.npz [--idx 1 2 ...] [--steps 20] [--h 0.3] [--seed 1] [--out out.npz]"""
import jetsys  # noqa
import sys, argparse, time
import numpy as np
from jetsys import JetSys
from jetlib import Solver, walk
ap = argparse.ArgumentParser()
ap.add_argument('src'); ap.add_argument('--idx', type=int, nargs='*', default=None)
ap.add_argument('--steps', type=int, default=20); ap.add_argument('--h', type=float, default=0.3)
ap.add_argument('--seed', type=int, default=1); ap.add_argument('--out', default='')
A = ap.parse_args()
sv = Solver(9, 'k')
S9 = sv.S
SL = {9: S9, 10: JetSys(10)}
maps = {}
for Lp, S in SL.items():
    key = {c: i for i, c in enumerate(S.cols)}
    maps[Lp] = np.array([key[c] for c in S9.cols])          # position of each stage-9 unknown in the stage-Lp vector


def rho(X, Lp, lam):
    S = SL[Lp]
    Z = np.zeros(S.n, dtype=X.dtype)
    Z[maps[Lp]] = X
    Z[S.collev >= 7] = 0
    rows = np.nonzero(S.rowlev >= 7)[0]; cols = np.nonzero(S.collev >= 7)[0]
    rs = lam ** (-(S.rowlev[rows] - 1.0)); cs = lam ** (S.collev[cols] - 1.0)
    b = S.residual(Z)[rows] * rs
    M = rs[:, None] * S.jacobian(Z)[np.ix_(rows, cols)] * cs[None, :]
    x, *_ = np.linalg.lstsq(M, -b, rcond=1e-11)
    return np.linalg.norm(M @ x + b) / np.linalg.norm(b)


Xs = np.load(A.src)['X']
idx = A.idx if A.idx is not None else list(range(len(Xs)))
rng = np.random.default_rng(A.seed)
rec = []
t0 = time.time()
for ix in idx:
    X = sv.polish(Xs[ix].copy())
    d = sv.describe(X)
    if d['null'] != 26:
        print('start %d: nullity %d, skipped' % (ix, d['null'])); continue
    pts = [X] + walk(sv, X, rng, A.steps, A.h)
    r10 = []
    for Y in pts:
        lam = sv.dilation(Y)
        q = sv.second_jet(Y)
        r9, r1 = rho(Y, 9, lam), rho(Y, 10, lam)
        r10.append(r1)
        rec.append([q['P'], q['T'], q['u11'], q['u12'], q['u21'], q['W0'], r9, r1])
    print('start %d: %d points, rho_9 max %.1e, rho_10 min %.3e median %.3e max %.3e  (W0 %.3f..%.3f) (%.0f s)'
          % (ix, len(pts), max(r[6] for r in rec[-len(pts):]), min(r10), float(np.median(r10)), max(r10),
             min(r[5] for r in rec[-len(pts):]), max(r[5] for r in rec[-len(pts):]), time.time() - t0), flush=True)
rec = np.array(rec)
print('ALL: %d points; rho_10: min %.3e, 5%% quantile %.3e, median %.3e' % (len(rec), rec[:, 7].min(), np.quantile(rec[:, 7], 0.05), np.median(rec[:, 7])))
if A.out:
    np.savez_compressed(A.out, rec=rec)
