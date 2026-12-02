"""X69 brief first test: sizes of the kappa-homogenised Macaulay matrices of the h0 = 0 plane core (core60 pickle).
Weights: unknowns by WEIGHTS (default level weights s1v 3, s2v 5, nr_k 2k-2, ni_k 2k-1), parameters t (g0), u (s0)
and kappa weight 1. For each generator: weighted top and bottom degree (kappa exponent range). For each D: number of
monomials (columns) and of rows m * F_j, split by a Z/2 parity if the system has one.
usage: sizes.py CORE.pkl Dmin Dmax [--w name=w,...]"""
import sys, pickle, argparse
from functools import lru_cache
ap = argparse.ArgumentParser(); ap.add_argument('core'); ap.add_argument('Dmin', type=int); ap.add_argument('Dmax', type=int)
ap.add_argument('--w', default='s1v=3,s2v=5,nr2=2,nr3=4,nr4=6,nr5=8,nr6=10,nr7=12,ni2=3,ni3=5,ni4=7,ni5=9,ni6=11,ni7=13,t=1,u=1')
a = ap.parse_args()
D = pickle.load(open(a.core, 'rb'))
names = D['names']
W = dict((kv.split('=')[0], int(kv.split('=')[1])) for kv in a.w.split(','))
w = [W[n] for n in names]
print('names', names, 'weights', w, '+ kappa 1')
tops, bots = [], []
for P in D['polys']:
    ds = [sum(x * y for x, y in zip(e, w)) for e in P]
    tops.append(max(ds)); bots.append(min(ds))
print('generator weighted top degrees', sorted(tops))
print('max top', max(tops), '; kappa exponent ranges (top - bottom):', sorted(t - b for t, b in zip(tops, bots)))
# parity: Z/2 gradings (null space mod 2 of exponent differences)
rows = []
for P in D['polys']:
    ex = list(P); e0 = ex[0]
    for e in ex[1:]:
        rows.append([(x - y) % 2 for x, y in zip(e, e0)])
# gaussian elimination mod 2
n = len(names)
piv = []
M = [r[:] for r in rows]
basis = []
rowsr = []
for r in M:
    v = int(''.join(map(str, r)), 2)
    for b in rowsr:
        if v ^ b < v:
            v ^= b
    if v:
        rowsr.append(v); rowsr.sort(reverse=True)
rank = len(rowsr)
print('Z/2 gradings: dimension', n - rank, '(of', n, 'variables; kappa gets the parity it needs per generator)')
wk = w + [1]
@lru_cache(maxsize=None)
def cnt(i, left):
    if i == len(wk) - 1:
        return 1 if left % wk[i] == 0 else 0
    s = 0; e = 0
    while e * wk[i] <= left:
        s += cnt(i + 1, left - e * wk[i]); e += 1
    return s
for d in range(a.Dmin, a.Dmax + 1):
    cols = cnt(0, d)
    nrows = sum(cnt(0, d - t) for t in tops if t <= d)
    print('D %3d: columns %14d  rows %14d  (dense upper bound %.1f GB at 8 B)' % (d, cols, nrows, 8.0 * min(cols, nrows) ** 2 / 2**30 if False else 8.0 * cols * min(cols, nrows) / 2**30), flush=True)
