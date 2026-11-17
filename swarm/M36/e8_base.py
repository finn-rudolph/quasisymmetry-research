"""M36 e8: M37's slice, numerically: fix the BASE point (P + u11, T + u12, T + u21) = (x, y, t) (the entries of
Hess_perp psi; x != 0 excludes all invariant jets, y != 0 gives W0 = -4y != 0) and leave (u11, T) free.  Random real or
complex starts; distinct stage-9 jets over the base point are collected (levels 3..6), with their stage-10 defect.
usage: e8_base.py x y t [--n 40] [--seed 1] [--complex] [--out file.npz]"""
import jetsys  # noqa
import sys, argparse, time
import numpy as np
from jetsys import JetSys
from jetlib import Solver
ap = argparse.ArgumentParser()
ap.add_argument('x', type=float); ap.add_argument('y', type=float); ap.add_argument('t', type=float)
ap.add_argument('--n', type=int, default=40); ap.add_argument('--seed', type=int, default=1)
ap.add_argument('--complex', action='store_true'); ap.add_argument('--out', default='')
A = ap.parse_args()
lincon = [({'P': 1, 'u11': 1}, A.x), ({'T': 1, 'u12': 1}, A.y), ({'T': 1, 'u21': 1}, A.t)]
sv = Solver(9, 'k', cplx=A.complex, lincon=lincon)
S9 = sv.S; S10 = JetSys(10)
key = {c: i for i, c in enumerate(S10.cols)}
mp10 = np.array([key[c] for c in S9.cols])


def rho10(X, lam):
    Z = np.zeros(S10.n, dtype=X.dtype); Z[mp10] = X; Z[S10.collev >= 7] = 0
    rows = np.nonzero(S10.rowlev >= 7)[0]; cols = np.nonzero(S10.collev >= 7)[0]
    rs = lam ** (-(S10.rowlev[rows] - 1.0)); cs = lam ** (S10.collev[cols] - 1.0)
    b = S10.residual(Z)[rows] * rs
    M = rs[:, None] * S10.jacobian(Z)[np.ix_(rows, cols)] * cs[None, :]
    x, *_ = np.linalg.lstsq(M, -b, rcond=1e-11)
    return np.linalg.norm(M @ x + b) / np.linalg.norm(b)


rng = np.random.default_rng(A.seed)
sols = []; hits = []; t0 = time.time(); nconv = 0
for trial in range(A.n):
    X, f, log, ok = sv.staged(rng)
    if not ok:
        continue
    X = sv.polish(X); nconv += 1
    lo = sv.low(X)
    for j, Y in enumerate(sols):
        if np.linalg.norm(lo - sv.low(Y)) < 1e-6 * (1 + np.linalg.norm(lo)):
            hits[j] += 1; break
    else:
        sols.append(X); hits.append(1)
        q = sv.second_jet(X); null, N, gap = sv.tangent(X)
        fm = (lambda v: '%+.4f%+.4fi' % (v.real, v.imag)) if A.complex else (lambda v: '%+.5f' % v)
        print('new #%d (trial %d): u11 %s T %s  s2 %s  null %d  rho_10 %.2e' % (len(sols), trial, fm(q['u11']), fm(q['T']), fm(q['s2']), null, rho10(X, sv.dilation(X))), flush=True)
print('base (%g, %g, %g): %d of %d starts converged, %d distinct stage-9 jets, hits %s (%.0f s)' % (A.x, A.y, A.t, nconv, A.n, len(sols), hits, time.time() - t0))
if A.out and sols:
    np.savez_compressed(A.out, X=np.array(sols))
