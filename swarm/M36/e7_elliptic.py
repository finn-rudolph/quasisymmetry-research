"""M36 e7: pick sampled points of Y' (runs/samp_A.npz) whose second jet is of ELLIPTIC type,
det Hess_perp psi = -(T + u12)(T + u21) - (P + u11)^2 > 0, rebuild the full stage-9 jet from the stored levels <= 5
(least-squares completion of the levels 6..9 + Gauss-Newton), and save it for refine.py / cert9.py.
usage: e7_elliptic.py out.npz [how many = 3]"""
import jetsys  # noqa
import sys
import numpy as np
from jetlib import Solver
out = sys.argv[1]; nmax = int(sys.argv[2]) if len(sys.argv) > 2 else 3
d = np.load('swarm/M36/runs/samp_A.npz')
Q, LOW, keep = d['Q'], d['LOW'], d['keep']
P, T, u11, u12, u21 = Q.T
detQ = -(T + u12) * (T + u21) - (P + u11) ** 2
W0 = -4 * (T + u12); s2 = (u12 + u21) / 2
score = np.where((detQ > 0.05) & (np.abs(W0) > 0.3) & (np.abs(u11) > 0.1) & (np.abs(P) > 0.1), detQ, -1)
print('candidates:', int((score > 0).sum()), ' largest det Q:', np.round(np.sort(detQ)[-5:], 3))
print('samples: %d, elliptic (det Q > 0): %d, hyperbolic: %d' % (len(Q), int((detQ > 0).sum()), int((detQ < 0).sum())))
order = np.argsort(-score)
sv = Solver(9, 'k')
rng = np.random.default_rng(0)
jets = []
for i in order[:12]:
    if score[i] <= 0 or len(jets) >= nmax:
        break
    X = sv.S.zero()
    X[keep] = LOW[i]
    svf = Solver(9, 'k', fixpar=dict(P=Q[i][0], T=Q[i][1], u11=Q[i][2], u12=Q[i][3], u21=Q[i][4]))   # second jet held fixed
    X, f, log, ok = svf.staged(rng, amp=0.0, X=X, n0=6)
    if not ok:
        print('sample %d: completion failed (%s)' % (i, log[-60:])); continue
    X = sv.polish(X)
    q = sv.describe(X)
    dq = -(q['T'] + q['u12']) * (q['T'] + q['u21']) - (q['P'] + q['u11']) ** 2
    print('sample %d: |R| %.1e  P %.4f T %.4f u11 %.4f u12 %.4f u21 %.4f  W0 %.4f s2 %.4f  det Q %.4f  null %d prank %d  (moved from stored second jet by %.1e)'
          % (i, np.linalg.norm(sv.res(X)), q['P'], q['T'], q['u11'], q['u12'], q['u21'], q['W0'], q['s2'], dq, q['null'], q['prank'],
             np.abs(np.array([q['P'], q['T'], q['u11'], q['u12'], q['u21']]) - Q[i]).max()))
    jets.append(X)
np.savez_compressed(out, X=np.array(jets))
