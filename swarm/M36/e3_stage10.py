"""M36 e3: search for REAL stage-L jets (default L = 10) at an axis-type point with W0 != 0, in the chart T + u12 = 1
(scale fixed by W0, k = chi_xz free), staged Gauss-Newton from random starts.  Outcomes are classified:
  JET   : converged (|R| < 1e-9) -> prints second jet, k, strain, nullity
  no    : not converged; prints the final residual and how far the stage-(L-1) part converged
usage: e3_stage10.py [--L 10] [--n 20] [--seed 1] [--chart W] [--maxit 200] [--amp 0.5] [--out file.npz]"""
import jetsys  # noqa
import sys, argparse, time
import numpy as np
from jetlib import Solver
ap = argparse.ArgumentParser()
ap.add_argument('--L', type=int, default=10); ap.add_argument('--n', type=int, default=20)
ap.add_argument('--seed', type=int, default=1); ap.add_argument('--chart', default='W')
ap.add_argument('--maxit', type=int, default=200); ap.add_argument('--amp', type=float, default=0.5)
ap.add_argument('--out', default=''); ap.add_argument('--complex', action='store_true')
A = ap.parse_args()
sv = Solver(A.L, A.chart, cplx=A.complex)
rng = np.random.default_rng(A.seed)
t0 = time.time(); jets = []; nfail = {}
for trial in range(A.n):
    X, f, log, ok = sv.staged(rng, amp=A.amp, maxit_top=A.maxit)
    if ok:
        X = sv.polish(X)
        d = sv.describe(X)
        jets.append(X)
        print('trial %3d: JET  |R| %.1e  %s' % (trial, np.linalg.norm(sv.res(X)), sv.fmt(d)), flush=True)
    else:
        st = log.split('FAILED at stage ')[-1]
        nfail[st] = nfail.get(st, 0) + 1
        d = sv.second_jet(X)
        print('trial %3d: no   |R| %.2e at stage %s  (k %.3g, u11 %.3g, s2 %.3g, P %.3g, |X| %.1e) [%s]'
              % (trial, f, st, abs(d['k']), abs(d['u11']), abs(d['s2']), abs(d['P']), np.linalg.norm(X), log.split(' FAILED')[0][-40:]), flush=True)
print('stage %d, chart %s: %d jets in %d trials; failures by stage: %s (%.0f s)' % (A.L, A.chart, len(jets), A.n, nfail, time.time() - t0))
if A.out and jets:
    np.savez_compressed(A.out, X=np.array(jets))
