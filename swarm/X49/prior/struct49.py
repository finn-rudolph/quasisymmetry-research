"""X49 prior-art check: structure of M48's model-J core (AX0)(i) at stage 10 over Q near the guard corners.
Last updated 2026-11-27 11:44 by the prior-art check of X49 (Claude Opus 5.5)

usage: swarm/sw run X49 swarm/X49/prior/struct49.py swarm/X47/scratch/coreq.pkl
Prints, for the 17 exact rows (names k3v1, k3v3, k4v4, h, s, g1):
  (a) every weight vector on the six variables for which all rows are homogeneous (nullspace over Q);
  (b) per row, the orders in the ideals (h, s), (h, g1), (s, g1), (h, s, g1), (h), (s), (g1), and whether the row
      vanishes on each corner face;
  (c) the (h, s, g1)-exponent supports: how g1 enters relative to s (e_g1 <= e_s ?) and the balance form
      e_h + 4 e_g1 vs e_s - e_g1 behind the pole cones v(s) + v(g1) = 4 v(h).
Exact (python-flint over Q); seconds.
"""
import sys, pickle
from flint import fmpq, fmpq_mat

D = pickle.load(open(sys.argv[1], 'rb'))
names = list(D['names']); print('names', names, 'params', D['params'], 'rows', len(D['polys']))
rows = [{m: fmpq(a, b) for m, (a, b) in P.items()} for P in D['polys']]
n = len(names)
ih, is_, ig = names.index('h'), names.index('s'), names.index('g1')

# (a) homogeneity weights: w . (m - m0) = 0 for all m in each row
diffs = []
for P in rows:
    ms = list(P)
    m0 = ms[0]
    for m in ms[1:]:
        diffs.append([m[j] - m0[j] for j in range(n)])
M = fmpq_mat(len(diffs), n, [fmpq(x) for r in diffs for x in r])
R = M.rref()[0]
rk = M.rank()
print('(a) rank of exponent differences %d of %d: %d independent homogeneity weights' % (rk, n, n - rk))
# nullspace
piv = []
Rl = [[R[i, j] for j in range(n)] for i in range(rk)]
for i in range(rk):
    for j in range(n):
        if Rl[i][j] != 0:
            piv.append(j); break
free = [j for j in range(n) if j not in piv]
for f in free:
    v = [fmpq(0)] * n; v[f] = fmpq(1)
    for i, pj in enumerate(piv):
        v[pj] = -Rl[i][f]
    print('    weight', dict(zip(names, [str(x) for x in v])))


# (b) orders
def order(P, idx):
    return min(sum(m[j] for j in idx) for m in P)


faces = {'h': [ih], 's': [is_], 'g1': [ig], 'h,s': [ih, is_], 'h,g1': [ih, ig], 's,g1': [is_, ig],
         'h,s,g1': [ih, is_, ig]}
print('(b) per-row order in each face ideal (0 = the row does not vanish on that face)')
print('    row terms ' + ' '.join('%7s' % f for f in faces))
for i, P in enumerate(rows):
    print('    %3d %5d ' % (i, len(P)) + ' '.join('%7d' % order(P, idx) for idx in faces.values()))

# (c) g1 vs s exponents; balance
print('(c) per row: max(e_g1 - e_s), min(e_s - e_g1), range of e_h + 4 e_g1 and of e_s - e_g1 over the support')
for i, P in enumerate(rows):
    dgs = [m[ig] - m[is_] for m in P]
    A = [m[ih] + 4 * m[ig] for m in P]
    B = [m[is_] - m[ig] for m in P]
    print('    %3d  max(e_g1-e_s)=%d  e_h+4e_g1 in [%d,%d]  e_s-e_g1 in [%d,%d]  deg_h<=%d deg_s<=%d deg_g1<=%d' % (
        i, max(dgs), min(A), max(A), min(B), max(B), max(m[ih] for m in P), max(m[is_] for m in P),
        max(m[ig] for m in P)))
