"""M36 e1: how many stage-9 jets lie over ONE second jet q in the image V' of the new component?
Take a real stage-9 jet X0 (seed), fix all five second-jet parameters at its values, and search again from many random
starts (real, or complex with --complex); cluster the solutions by their coefficients of levels 3..6.
usage: e1_fibre.py [--seed 2] [--pick 0] [--n 40] [--complex] [--src file.npz --idx i]"""
import sys, argparse, time
import jetsys  # noqa (thread cap before numpy)
import numpy as np
from jetlib import Solver, PARNAMES
ap = argparse.ArgumentParser()
ap.add_argument('--seed', type=int, default=2); ap.add_argument('--n', type=int, default=40)
ap.add_argument('--complex', action='store_true')
ap.add_argument('--src', default='swarm/M36/runs/s9_seed2.npz'); ap.add_argument('--idx', type=int, default=1)
ap.add_argument('--amp', type=float, default=0.5)
A = ap.parse_args()
X0 = np.load(A.src)['X'][A.idx]
sv0 = Solver(9, 'k')
X0 = sv0.polish(X0)
d0 = sv0.describe(X0)
print('base jet:', sv0.fmt(d0))
q = {nm: d0[nm] for nm in PARNAMES}
sv = Solver(9, 'k', fixpar=q, cplx=A.complex)
rng = np.random.default_rng(1000 + A.seed)
sols = []; counts = []
t0 = time.time(); nconv = 0
for trial in range(A.n):
    X, f, log, ok = sv.staged(rng, amp=A.amp)
    if not ok:
        continue
    X = sv.polish(X)
    nconv += 1
    lo = sv.low(X)
    for j, s in enumerate(sols):
        if np.linalg.norm(lo - sv.low(s)) < 1e-6 * (1 + np.linalg.norm(lo)):
            counts[j] += 1; break
    else:
        sols.append(X); counts.append(1)
        d = sv.describe(X)
        print('  new solution #%d (trial %d): |low - base| = %.2e, null %d, max|low| %.2e, odd %.1e'
              % (len(sols), trial, np.linalg.norm(lo - sv0.low(X0).astype(lo.dtype)), d['null'], np.abs(lo).max(), d['odd']), flush=True)
print('converged %d of %d; distinct solutions over this second jet: %d, hit counts %s (%.0f s)' % (nconv, A.n, len(sols), counts, time.time() - t0))
