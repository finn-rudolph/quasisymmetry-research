"""M36 e6: stage-9 jets over second jets of SYMMETRIC type (P = u11 = 0 held fixed; T, u12, u21 free), from general
(non-invariant) random starts.  Question (M32's job I9): are all of them invariant under the half-turn about e_x?
Prints for each converged jet the size of the sigma-odd part, the strain s2, W0, the nullity and the parameter rank.
usage: e6_symtype.py [--n 30] [--seed 1] [--out file.npz]"""
import jetsys  # noqa
import sys, argparse, time
import numpy as np
from jetlib import Solver
ap = argparse.ArgumentParser()
ap.add_argument('--n', type=int, default=30); ap.add_argument('--seed', type=int, default=1)
ap.add_argument('--out', default=''); ap.add_argument('--amp', type=float, default=0.5)
A = ap.parse_args()
sv = Solver(9, 'k', fixpar={'P': 0.0, 'u11': 0.0})
rng = np.random.default_rng(A.seed)
t0 = time.time(); jets = []; cls = {'invariant': 0, 'NON-invariant': 0, 'S=0': 0, 'W0=0': 0}
for trial in range(A.n):
    X, f, log, ok = sv.staged(rng, amp=A.amp)
    if not ok:
        continue
    X = sv.polish(X)
    d = sv.describe(X)
    rel = d['odd'] / d['norm']
    if abs(d['s2']) < 1e-7:
        c = 'S=0'
    elif abs(d['W0']) < 1e-7:
        c = 'W0=0'
    else:
        c = 'invariant' if rel < 1e-8 else 'NON-invariant'
    cls[c] += 1
    jets.append(X)
    print('trial %3d: %-13s odd/|X| %.1e  T %+.4f u12 %+.4f u21 %+.4f  s2 %+.4f W0 %+.4f  null %d prank %d'
          % (trial, c, rel, d['T'], d['u12'], d['u21'], d['s2'], d['W0'], d['null'], d['prank']), flush=True)
print('symmetric-type second jets, stage 9: %d converged of %d: %s (%.0f s)' % (len(jets), A.n, cls, time.time() - t0))
if A.out and jets:
    np.savez_compressed(A.out, X=np.array(jets))
