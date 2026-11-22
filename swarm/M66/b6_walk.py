# Last updated 2026-11-22 02:11 by M66 (Claude Fable 5.2)
"""M66 b6: neighbours of a real jet of Y' on the same real component (M36's random walk: tangent step + Gauss-Newton),
stored as an npz of M36's format for `b3_homotopy.py`.
usage: swarm/sw run M66 swarm/M66/b6_walk.py file.npz index nsteps seed out.npz"""
import sys
sys.path.insert(0, 'swarm/M36')
import jetsys  # noqa
import numpy as np
from jetlib import Solver, walk

path, K, nsteps, seed, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
X = np.load(path)['X'][K].real.copy()
sv = Solver(9, 'k')
rng = np.random.default_rng(seed)
pts = walk(sv, X, rng, nsteps, h=0.3)
print('%d of %d walk steps accepted' % (len(pts), nsteps))
for i, Y in enumerate(pts):
    q = sv.second_jet(Y)
    if i % 5 == 4 or i == len(pts) - 1:
        print('   point %2d: P %+.4f u11 %+.4f T %+.4f u12 %+.4f u21 %+.4f s2 %+.3f W0 %+.3f residual %.1e max|X| %.1e'
              % (i, q['P'], q['u11'], q['T'], q['u12'], q['u21'], q['s2'], q['W0'], np.linalg.norm(sv.res(Y)),
                 np.abs(Y).max()))
np.savez_compressed(out, X=np.array(pts))
