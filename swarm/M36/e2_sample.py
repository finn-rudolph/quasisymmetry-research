"""M36 e2: sample the real stage-9 variety at axis-type points away from the invariant family: several independent
starts (staged search), from each a random walk.  Stores the second jets and the coefficients of levels <= 5.
usage: e2_sample.py seed nstarts nsteps out.npz [h=0.3]"""
import sys, time
import jetsys  # noqa (thread cap before numpy)
import numpy as np
from jetlib import Solver, PARNAMES, walk
seed, nstarts, nsteps, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
h = float(sys.argv[5]) if len(sys.argv) > 5 else 0.3
sv = Solver(9, 'k')
rng = np.random.default_rng(seed)
keep = sv.lev <= 5
Q = []; LOW = []; SRC = []
t0 = time.time(); got = 0
while got < nstarts:
    X, f, log, ok = sv.staged(rng)
    if not ok:
        continue
    X = sv.polish(X)
    d = sv.describe(X)
    if d['null'] != 26 or abs(d['W0']) < 1e-3 or abs(d['u11']) + abs(d['s2']) < 1e-6:
        continue
    got += 1
    pts = [X] + walk(sv, X, rng, nsteps, h)
    for Y in pts:
        s = sv.S.second_jet(Y)
        Q.append(s[:5]); LOW.append(Y[keep]); SRC.append(got)
    print('start %d: %d points, total %d (%.0f s)' % (got, len(pts), len(Q), time.time() - t0), flush=True)
    np.savez_compressed(out, Q=np.array(Q), LOW=np.array(LOW), SRC=np.array(SRC), keep=np.nonzero(keep)[0])
print('done:', len(Q), 'points')
