"""M61: weight search for weighted F4 by Kummer substitution (knowledge K70; the logic of swarm/M61/prior/w61.py and
swarm/M60/wsearch60.py) on any msolve input. Integer weights 1..B on the unknowns (parameters weight --pw, the last
variable, the Rabinowitsch one, and the last polynomial left out); a vector is admissible if every unknown occurs in
some weighted top form; admissible vectors are sorted by (max weighted degree, sum of weighted degrees). Exhaustive
when B^n <= --max, otherwise --max random vectors plus the all-ones vector. If no vector is admissible, the best by
(number of covered unknowns, max weighted degree, sum) are printed instead.
Last updated 2026-11-21 10:24 by M61 (Claude Opus 5.5)
usage: swarm/sw run M61 swarm/M61/wsearch.py FILE.ms --params h0,g0 [--B 5] [--pw 1] [--max 20000] [--seed 1]"""
import argparse, itertools, random
import numpy as np
from qslib import msolve

ap = argparse.ArgumentParser()
ap.add_argument('path')
ap.add_argument('--params', default='g0')
ap.add_argument('--B', type=int, default=5)
ap.add_argument('--pw', type=int, default=1)
ap.add_argument('--max', type=int, default=20000)
ap.add_argument('--seed', type=int, default=1)
ap.add_argument('--top', type=int, default=10)
A = ap.parse_args()
r = msolve.parse_input(open(A.path).read())
names = list(r.variables)
pars = [q for q in A.params.split(',') if q in names]
xi = [i for i, n in enumerate(names[:-1]) if n not in pars]
pi = [names.index(q) for q in pars]
polys = [np.array([[m[i] for i in xi + pi] for m in P.keys()], dtype=np.int64) for P in r.polys[:-1]]
n = len(xi)
if A.B ** n <= A.max:
    vecs = list(itertools.product(range(1, A.B + 1), repeat=n))
else:
    rng = random.Random(A.seed)
    vecs = {tuple([1] * n)}
    while len(vecs) < A.max:
        vecs.add(tuple(rng.randint(1, A.B) for _ in range(n)))
    vecs = sorted(vecs)
W = np.array([list(a) + [A.pw] * len(pi) for a in vecs], dtype=np.int64)
maxd = np.zeros(len(W), np.int64); sumd = np.zeros(len(W), np.int64); cover = np.zeros((len(W), n), bool)
for E in polys:
    Ex = (E[:, :n] > 0).astype(np.int32)
    wd = W @ E.T
    top = wd.max(axis=1)
    maxd = np.maximum(maxd, top); sumd += top
    cover |= ((wd == top[:, None]).astype(np.int32) @ Ex) > 0
ok = np.where(cover.all(axis=1))[0]
print('%d of %d weight vectors cover every unknown %s (parameter weight %d)' % (len(ok), len(W), [names[i] for i in xi], A.pw))
for k in sorted(ok, key=lambda k: (maxd[k], sumd[k]))[:A.top]:
    print('w=%s maxdeg %d sumdeg %d' % (','.join('%s=%d' % (names[i], W[k][j]) for j, i in enumerate(xi)), maxd[k], sumd[k]))
if len(ok) == 0:
    cnt = cover.sum(axis=1)
    print('none covers all; best by (covered unknowns desc, maxdeg, sumdeg):')
    for k in sorted(range(len(W)), key=lambda k: (-cnt[k], maxd[k], sumd[k]))[:A.top]:
        print('w=%s covered %d maxdeg %d sumdeg %d cover %s' % (','.join('%s=%d' % (names[i], W[k][j]) for j, i in enumerate(xi)),
              cnt[k], maxd[k], sumd[k], ''.join('1' if c else '0' for c in cover[k])))
k1 = [k for k, v in enumerate(vecs) if all(x == 1 for x in v)][0]
print('all ones: maxdeg %d sumdeg %d cover %s' % (maxd[k1], sumd[k1], ''.join('1' if c else '0' for c in cover[k1])))
