"""M141: local dimension of V = {N_0 = N_2 = ... = 0} at census survivors: rank mod p of the Jacobian of
(N_0, N_2, ..., N_K) with respect to the 12 census coordinates, by Hurwitz series mod p^2:
dN/dx_i = (N(x + p e_i) - N(x)) / p mod p. 12 - rank is the dimension of the tangent space of V(K) at the point
(an upper bound for the local dimension of V; equal to it at a smooth point of V).
Usage: jac.py p K file.json [file.json ...] [--vac]
--vac: also the rank with respect to the 9 vacuum coordinates (I2, pp, I4 left out), for points on the vacuum slice.
"""
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import field  # noqa: E402

p = int(sys.argv[1])
K = int(sys.argv[2])
VAC = '--vac' in sys.argv
files = [f for f in sys.argv[3:] if not f.startswith('--')]
q = p * p
keys = ['k0', 'P1', 'T0', 'nu', 'b20', 'b02', 'I2', 'pp', 'c30', 'c12', 'j2', 'I4']
surv = []
for f in files:
    surv += json.load(open(f))['survivors']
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


out = []
cnt = Counter()
for s in range(0, len(surv), 40):
    ch = surv[s:s + 40]
    base = np.array([[x[k] for k in keys] for x in ch], dtype=np.int64)
    pts = np.repeat(base, 13, axis=0)
    for i in range(12):
        pts[np.arange(len(ch)) * 13 + 1 + i, i] += p
    C = {k: pts[:, keys.index(k)] for k in field.CONST}
    xi, _, _, _ = F.run(pts[:, 0], pts[:, 1], pts[:, 2], C, K)
    for j in range(len(ch)):
        x0 = xi[:, j * 13]
        assert (x0[0::2] % p == 0).all(), 'not a survivor mod p'
        Jm = np.array([[((xi[n, j * 13 + 1 + i] - x0[n]) % q) // p for n in range(0, K + 1, 2)] for i in range(12)])
        r = rank_mod_p(Jm)
        # rank of the conditions up to each order
        rr = [rank_mod_p(Jm[:, :m]) for m in range(1, K // 2 + 2)]
        rv = rank_mod_p(Jm[[i for i in range(12) if keys[i] not in ('I2', 'pp', 'I4')]]) if VAC else None
        cnt[(r, tuple(rr), rv)] += 1
        out.append({'pt': ch[j], 'rank': r, 'ranks_by_order': rr, 'rank_vacuum_coords': rv})
for k, v in sorted(cnt.items()):
    print('%4d points: Jacobian rank %d (tangent dim %d); ranks after N_0, N_2, ...: %s%s' % (
        v, k[0], 12 - k[0], k[1], '' if k[2] is None else '; rank in the 9 vacuum coordinates %d' % k[2]))
Path(HERE / 'scratch' / 'jac_out.json').write_text(json.dumps(out))
