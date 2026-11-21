"""M61 prior-art check: weight search for weighted F4 by Kummer substitution (knowledge K70; logic of
swarm/M60/wsearch60.py) on an msolve input: integer weights 1..B on the unknowns (parameters and the inverse variable
zt weight 1), keep the weight vectors for which every unknown occurs in some weighted top form, sort by (max weighted
degree, sum of weighted degrees). The last polynomial (the Rabinowitsch equation) is left out, as in M60.
Last updated 2026-11-21 08:58 by the brief writer of M61 (Claude Opus 5.5)
usage: swarm/sw run M61 swarm/M61/prior/w61.py FILE.ms --params g0 [--B 5]"""
import argparse, itertools
import numpy as np
from qslib import msolve

ap = argparse.ArgumentParser()
ap.add_argument('path')
ap.add_argument('--params', default='g0')
ap.add_argument('--B', type=int, default=5)
A = ap.parse_args()
r = msolve.parse_input(open(A.path).read())
names = list(r.variables)
pars = [q for q in A.params.split(',') if q in names]
xi = [i for i, n in enumerate(names) if n not in pars and n != 'zt']
pi = [names.index(q) for q in pars]
polys = [np.array([[m[i] for i in xi + pi] for m in P.keys()], dtype=np.int64) for P in r.polys[:-1]]
W = np.array([list(a) + [1] * len(pi) for a in itertools.product(range(1, A.B + 1), repeat=len(xi))])
maxd = np.zeros(len(W), int); sumd = np.zeros(len(W), int); cover = np.zeros((len(W), len(xi)), bool)
for E in polys:
    Ex = (E[:, :len(xi)] > 0).astype(np.int32)
    wd = W @ E.T
    top = wd.max(axis=1)
    maxd = np.maximum(maxd, top); sumd += top
    cover |= ((wd == top[:, None]).astype(np.int32) @ Ex) > 0
ok = np.where(cover.all(axis=1))[0]
print('%d of %d weight vectors cover every unknown %s' % (len(ok), len(W), [names[i] for i in xi]))
for k in sorted(ok, key=lambda k: (maxd[k], sumd[k]))[:10]:
    print('w=%s maxdeg %d sumdeg %d' % (','.join('%s=%d' % (names[i], W[k][j]) for j, i in enumerate(xi)), maxd[k], sumd[k]))
k1 = int(np.where((W == 1).all(axis=1))[0][0])
print('standard: maxdeg %d sumdeg %d cover %s' % (maxd[k1], sumd[k1], cover[k1].tolist()))
