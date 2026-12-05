"""M141 referee: Jacobian rank of the jet map y -> (N_0, N_2, ..., N_K) at RANDOM points (not survivors), mod p.

If the rank at random points is already < 12, the saturation is a property of the map in characteristic p
(every fiber, V's included, has dimension >= 12 - rank mod p), not of the survivors.
Same Hurwitz evaluator as the lane (field.Field over Z/p^2), but no survivor assertion.
Usage: generic_rank.py p K npts [seed]
"""
import sys
from collections import Counter
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'lane'))
import field  # noqa: E402

p, K, npts = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
seed = int(sys.argv[4]) if len(sys.argv) > 4 else 1
rng = np.random.default_rng(seed)
q = p * p
keys = ['k0', 'P1', 'T0', 'nu', 'b20', 'b02', 'I2', 'pp', 'c30', 'c12', 'j2', 'I4']
F = field.Field(q)


def rank_mod_p(M):
    M = M.copy() % p
    r = 0
    rows, cols = M.shape
    for c in range(cols):
        piv = next((i for i in range(r, rows) if M[i, c]), None)
        if piv is None:
            continue
        M[[r, piv]] = M[[piv, r]]
        M[r] = M[r] * pow(int(M[r, c]), -1, p) % p
        for i in range(rows):
            if i != r and M[i, c]:
                M[i] = (M[i] - M[i, c] * M[r]) % p
        r += 1
    return r


base = rng.integers(0, p, size=(npts, 12))
for j in (0, 2, 3):                      # k0, T0, nu nonzero
    base[:, j] = rng.integers(1, p, size=npts)
pts = np.repeat(base, 13, axis=0)
for i in range(12):
    pts[np.arange(npts) * 13 + 1 + i, i] += p
C = {k: pts[:, keys.index(k)] for k in field.CONST}
xi, _, _, _ = F.run(pts[:, 0], pts[:, 1], pts[:, 2], C, K)
cnt = Counter()
for j in range(npts):
    x0 = xi[:, j * 13]
    Jm = np.array([[((xi[n, j * 13 + 1 + i] - x0[n]) % q) // p for n in range(0, K + 1, 2)] for i in range(12)])
    rr = tuple(rank_mod_p(Jm[:, :m]) for m in range(1, K // 2 + 2))
    odd = all((xi[n, j * 13] % p) == 0 for n in range(1, K + 1, 2))
    cnt[(rr, odd)] += 1
print('p = %d, K = %d, %d random points (seed %d)' % (p, K, npts, seed))
for (rr, odd), v in sorted(cnt.items(), key=lambda t: -t[1]):
    print('%4d points: final rank %d; ranks after N_0, N_2, ...: %s; odd N vanish: %s' % (v, rr[-1], rr, odd))
