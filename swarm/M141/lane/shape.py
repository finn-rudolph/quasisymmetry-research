"""M141: shape tests on census survivors, from the Hurwitz jets mod p (order N):
  - k2 = kappa^2 solves f'' = -c f + d (X31's axes: c = 4 omega^2)?  test: f_(n+2) f_2 = f_4 f_n for even n >= 2
  - T kappa^2 affine in kappa^2 (X31: T = (om - nu)(A - 1/kappa^2))?  rank of the jet vectors of k2, T k2 (orders >= 1)
  - P kappa proportional to kappa' (X31: P = (1 - nu/om) kappa'/kappa)?  rank of jets of P kappa, kappa'
Usage: shape.py p N file.json [...]
"""
import json
import sys
from collections import Counter
from math import comb
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import field  # noqa: E402

p = int(sys.argv[1])
N = int(sys.argv[2])
surv = []
for f in sys.argv[3:]:
    surv += json.load(open(f))['survivors']
F = field.Field(p)
keys = ['k0', 'P1', 'T0', 'nu', 'b20', 'b02', 'I2', 'pp', 'c30', 'c12', 'j2', 'I4']


def mul(a, b):
    n = len(a)
    return np.array([sum(comb(m, k) * a[k] * b[m - k] for k in range(m + 1)) % p for m in range(n)], dtype=np.int64)


def rank(M):
    M = np.array(M, dtype=np.int64) % p
    r = 0
    for c in range(M.shape[1]):
        piv = next((i for i in range(r, M.shape[0]) if M[i, c]), None)
        if piv is None:
            continue
        M[[r, piv]] = M[[piv, r]]
        M[r] = M[r] * pow(int(M[r, c]), -1, p) % p
        for i in range(M.shape[0]):
            if i != r and M[i, c]:
                M[i] = (M[i] - M[i, c] * M[r]) % p
        r += 1
    return r


cnt = Counter()
for s in range(0, len(surv), 300):
    ch = surv[s:s + 300]
    arr = np.array([[x[k] for k in keys] for x in ch], dtype=np.int64)
    C = {k: arr[:, keys.index(k)] for k in field.CONST}
    xi, K, PP, TT = F.run(arr[:, 0], arr[:, 1], arr[:, 2], C, N)
    for j in range(len(ch)):
        k = K[:N + 1, j]
        P = PP[:N + 1, j]
        T = TT[:N + 1, j]
        k2 = mul(k, k)
        Tk2 = mul(T, k2)
        Pk = mul(P, k)
        k1 = K[1:N + 2, j]
        ev = [n for n in range(2, N - 1, 2)]
        harm = all((k2[n + 2] * k2[2] - k2[4] * k2[n]) % p == 0 for n in ev)
        aff = rank([k2[1:], Tk2[1:]]) <= 1
        prop = rank([Pk, k1]) <= 1
        kc = (k[1:] == 0).all()
        cnt[('kappa const' if kc else 'kappa var', 'k2 harmonic' if harm else '-', 'T affine in 1/k2' if aff else '-',
             'P ~ kappa\'/kappa' if prop else '-')] += 1
for k, v in sorted(cnt.items(), key=lambda t: -t[1]):
    print(v, k)
