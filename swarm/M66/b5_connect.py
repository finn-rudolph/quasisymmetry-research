# Last updated 2026-11-22 02:10 by M66 (Claude Fable 5.2)
"""M66 b5: are two real jets of Y' on the same real sheet?  Continuation over the segment between their (T, u12, u21).

Float64, M36's tools.  From jet A, pin (T, u12, u21) on the straight segment to the values of jet B (P, u11 and all
other coefficients free), Gauss-Newton at each of N steps from the previous point.  At the end compare the 6-jet with
jet B (the affine fibre of levels 7-9 is ignored).
usage: swarm/sw run M66 swarm/M66/b5_connect.py fileA idxA fileB idxB [N]
"""
import sys
sys.path.insert(0, 'swarm/M36')
import jetsys  # noqa
import numpy as np
from jetlib import Solver

fa, ia, fb, ib = sys.argv[1], int(sys.argv[2]), sys.argv[3], int(sys.argv[4])
N = int(sys.argv[5]) if len(sys.argv) > 5 else 20
XA = np.load(fa)['X'][ia].real.copy()
XB = np.load(fb)['X'][ib].real.copy()
sv = Solver(9, 'k')
qa, qb = sv.second_jet(XA), sv.second_jet(XB)
low = (sv.lev <= 6) & (sv.lev >= 2)
print('A: P %+.4f u11 %+.4f T %+.4f u12 %+.4f u21 %+.4f' % (qa['P'], qa['u11'], qa['T'], qa['u12'], qa['u21']))
print('B: P %+.4f u11 %+.4f T %+.4f u12 %+.4f u21 %+.4f' % (qb['P'], qb['u11'], qb['T'], qb['u12'], qb['u21']))
X = XA.copy()
ok = True
for k in range(1, N + 1):
    lam = k / N
    tgt = {nm: float((1 - lam) * qa[nm] + lam * qb[nm]) for nm in ('T', 'u12', 'u21')}
    Xn = X.copy()
    Xn[sv.S.ic[(1, 1, 0)]] = -tgt['T']
    Xn[sv.S.iu[0][(0, 1, 0)]] = tgt['u12']
    Xn[sv.S.iu[1][(1, 0, 0)]] = tgt['u21']
    svp = Solver(9, 'k', fixpar=tgt)
    Xn, f, it, st = svp.gn_stage(Xn, 9, maxit=80, tol=1e-11)
    if not (f < 1e-8):
        print('   step %d of %d: Gauss-Newton failed (f = %.1e)' % (k, N, f))
        ok = False
        break
    X = svp.polish(Xn, 2)
q = sv.second_jet(X)
d6 = np.linalg.norm((X - XB)[low]) / np.linalg.norm(XB[low])
print('end: P %+.5f u11 %+.5f T %+.4f u12 %+.4f u21 %+.4f; residual %.1e; relative distance of the 6-jet from B: %.2e'
      % (q['P'], q['u11'], q['T'], q['u12'], q['u21'], np.linalg.norm(sv.res(X)), d6))
print('VERDICT: %s' % ('A and B are on the same real sheet over (T, u12, u21)' if ok and d6 < 1e-6 else
                       'not shown (%s)' % ('another sheet over the same (T, u12, u21)' if ok else 'continuation failed')))
