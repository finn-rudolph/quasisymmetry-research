"""Small check for the strategy panel (fable): directions at infinity of X64's prolonged level-4 conditions.

For the numerators N_k of X^k Xi_4 (k = 1..K) in X64's phase-quotient coordinates (t, a, c, d, u, v, j), at X64's
random constants mod 65537, test integer weight vectors w in a box: w survives if for every k the initial form
in_w(N_k) (terms minimising <w, exponent>) has at least two terms. A subvariety Z of {N_k = 0} in the torus can only
approach the toric boundary along surviving directions (Trop(Z) lies in the tropical prevariety).
Read-only use of swarm/X64/lane/r4_mod.py.
"""
import itertools
import sys
import time

import numpy as np

sys.path.insert(0, sys.argv[1])
from r4_mod import Model  # noqa: E402

K = int(sys.argv[2])
BOX = int(sys.argv[3])
seed = int(sys.argv[4]) if len(sys.argv) > 4 else 64
mode = sys.argv[5] if len(sys.argv) > 5 else 'quotient'

model = Model(65537, seed, False, mode)
names = model.names
n = len(names)
print('coordinates', names, 'delta', model.delta, 'params', model.params, flush=True)

num, den = model.num0, model.den0
supports = []
for k in range(1, K + 1):
    t0 = time.monotonic()
    num, den = model.prolong(num, den)
    E = np.array(num.monoms(), dtype=np.int32)
    E -= E.min(axis=0)  # remove the monomial content (units on the torus)
    supports.append(E)
    print('k', k, 'terms', len(E), 'max exps', E.max(axis=0).tolist(), 'sec', round(time.monotonic() - t0, 2),
          flush=True)

W = np.array([w for w in itertools.product(range(-BOX, BOX + 1), repeat=n) if any(w)], dtype=np.int32)
# keep primitive vectors only
g = np.gcd.reduce(np.abs(W), axis=1)
W = W[g == 1]
print('weight vectors tested', len(W), flush=True)

alive = W
for k, E in enumerate(supports, start=1):
    keep = np.zeros(len(alive), dtype=bool)
    chunk = max(1, 40_000_000 // max(1, len(E)))
    for i in range(0, len(alive), chunk):
        V = E @ alive[i:i + chunk].T  # terms x weights
        mn = V.min(axis=0)
        keep[i:i + chunk] = (V == mn).sum(axis=0) >= 2
    alive = alive[keep]
    print('after N_%d: %d directions survive' % (k, len(alive)), flush=True)
    if len(alive) == 0:
        break

print('survivors (weights for %s):' % (names,))
if len(alive):
    rank = np.linalg.matrix_rank(alive.astype(float))
    print('rank of the survivors', rank)
    for w in alive[:400]:
        sizes = []
        for E in supports:
            v = E @ w
            sizes.append(int((v == v.min()).sum()))
        print(w.tolist(), 'initial-form sizes', sizes)
