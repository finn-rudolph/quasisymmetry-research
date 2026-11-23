"""Near-gradings of CORE10: for weights (w_x; w_p) the 'spread' of a polynomial is max - min of the weighted
degree over its terms.  Under the ray scaling (h0,g0,s0) -> lam (h0,g0,s0), x_i -> lam^w_i x_i, the spread is the
degree in lam (i.e. in k, the scale that was normalised to 1) of the polynomial on a ray through the origin.
Read-only use of swarm/M46/m46lib.py and its cache."""
import sys, itertools, time
sys.path.insert(0, 'swarm/M46')
import numpy as np
import m46lib as L
core = L.load_core('stage10')
polys = []
for q in core:
    E = np.array(list(q.keys()), dtype=np.int64)               # x-exponents
    # per x-monomial: min and max of the total parameter degree, and per-parameter exponents list
    A = [np.array(list(cp.keys()), dtype=np.int64) for cp in q.values()]
    polys.append((E, A))

def spread(w, wp=(1, 1, 1)):
    wp = np.array(wp); w = np.array(w)
    out = []
    for E, A in polys:
        base = E @ w
        hi = max(b + (a @ wp).max() for b, a in zip(base, A))
        lo = min(b + (a @ wp).min() for b, a in zip(base, A))
        out.append((int(hi - lo), int(lo), int(hi)))
    return out

t0 = time.time()
# brute force over x-weights with all parameter weights 1
pre = []
for E, A in polys:
    pmax = np.array([a.sum(1).max() for a in A]); pmin = np.array([a.sum(1).min() for a in A])
    pre.append((E, pmin, pmax))
best = []
R = range(-3, 9)
for w in itertools.product(R, repeat=5):
    wv = np.array(w)
    tot = 0; mx = 0
    for E, pmin, pmax in pre:
        b = E @ wv
        s = (b + pmax).max() - (b + pmin).min()
        tot += s; mx = max(mx, s)
    best.append((mx, tot, w))
best.sort()
print('params weight 1; x-weights in', (R[0], R[-1]), '; best 12 by max spread (max, total, w):')
for b in best[:12]:
    print('  ', b)
print('spreads at the best w:', [s[0] for s in spread(best[0][2])])
for w in [(2, 3, 2, 3, 2), (2, 4, 1, 3, 2), (0, 0, 0, 0, 0)]:
    print('w =', w, 'spreads', [s[0] for s in spread(w)])
print('hidden grading of the B-tops (3,1,4,2,3 | 5,5,5): spreads', [s[0] for s in spread((3, 1, 4, 2, 3), (5, 5, 5))])
print('time %.1f s' % (time.time() - t0))
