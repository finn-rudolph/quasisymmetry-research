"""M141 referee: is the p-curvature X^[p] parallel to X at the census survivors?

At a symmetric point y0 the field X and its p-th power X^[p] (a derivation in characteristic p) both point into the
4-dim odd space (kappa', P, P'', T'):  X(y0) ~ (k'', P', P''', T'')(s0),  X^[p](y0) ~ (k^(p+1), P^(p), P^(p+2), T^(p+1))(s0).
Prints the rank of the 2 x 4 matrix [X; X^[p]] at survivors (file) and at random points.
Usage: pcurv.py p file.json [--random n]
"""
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'lane'))
import field  # noqa: E402

p = int(sys.argv[1])
F = field.Field(p)
keys = ['k0', 'P1', 'T0', 'nu', 'b20', 'b02', 'I2', 'pp', 'c30', 'c12', 'j2', 'I4']


def rank_mod_p(M):
    M = [list(map(int, r)) for r in M]
    r = 0
    for c in range(len(M[0])):
        piv = next((i for i in range(r, len(M)) if M[i][c] % p), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        iv = pow(M[r][c], -1, p)
        M[r] = [x * iv % p for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] % p:
                f = M[i][c]
                M[i] = [(a - f * b) % p for a, b in zip(M[i], M[r])]
        r += 1
    return r


def analyse(base, label):
    base = np.array(base, dtype=np.int64)
    C = {k: base[:, keys.index(k)] for k in field.CONST}
    N = 3 * p + 4
    xi, K, PP, TT = F.run(base[:, 0], base[:, 1], base[:, 2], C, N)
    cnt = Counter()
    for j in range(len(base)):
        v1 = [K[2, j], PP[1, j], PP[3, j], TT[2, j]]
        vp = [K[p + 1, j], PP[p, j], PP[p + 2, j], TT[p + 1, j]]
        vp2 = [K[2 * p + 1, j], PP[2 * p, j], PP[2 * p + 2, j], TT[2 * p + 1, j]]
        surv = all(int(x) % p == 0 for x in xi[:, j])
        cnt[(surv, rank_mod_p([v1]), rank_mod_p([v1, vp]), rank_mod_p([v1, vp, vp2]))] += 1
    print(label)
    for k, v in sorted(cnt.items()):
        print('  %5d points: xi jets zero to order %d: %s; rank X: %d; rank [X, X^p]: %d; rank [X, X^p, X^2p-ish]: %d'
              % (v, N, k[0], k[1], k[2], k[3]))


args = [a for a in sys.argv[2:] if a.endswith(".json")]
for f in args:
    d = json.load(open(f))
    s = d['survivors'] if isinstance(d, dict) else d
    analyse([[x[k] for k in keys] for x in s], f)
if '--random' in sys.argv:
    n = int(sys.argv[sys.argv.index('--random') + 1])
    rng = np.random.default_rng(3)
    b = rng.integers(0, p, size=(n, 12))
    for j in (0, 2, 3):
        b[:, j] = rng.integers(1, p, size=n)
    analyse(b, 'random points')
