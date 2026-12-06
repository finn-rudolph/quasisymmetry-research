"""M141 late referee: the T-constant quartic class in closed form, checked on census points mod p (Taylor coefficients
up to order p - 2): 4 nu^2 k0^2 = -1, T = T0 = -nu k0^2, P1 = -(1 + k0^4)/(4 k0^2), P' = P^2 + P1, kappa^2 = k0^2 - 4 P^2.
Usage: tconst_form.py p file.json"""
import json
import sys
from math import factorial
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lane'))
import field  # noqa: E402

p = int(sys.argv[1])
S = json.load(open(sys.argv[2]))['survivors']
F = field.Field(p)
N = p - 2
keys = ['k0', 'P1', 'T0', 'nu', 'b20', 'b02', 'I2', 'pp', 'c30', 'c12', 'j2', 'I4']
ok = 0
for c0 in range(0, len(S), 200):
    ch = S[c0:c0 + 200]
    b = np.array([[s[k] for k in keys] for s in ch], dtype=np.int64)
    C = {k: b[:, keys.index(k)] for k in field.CONST}
    xi, K, PP, TT = F.run(b[:, 0], b[:, 1], b[:, 2], C, N)
    inv = lambda a: pow(int(a) % p, -1, p)
    for j, s in enumerate(ch):
        tay = lambda H: [int(H[n, j]) * inv(factorial(n)) % p for n in range(N + 1)]
        k, P, T = tay(K), tay(PP), tay(TT)
        mul = lambda a, c: [sum(a[i] * c[n - i] for i in range(n + 1)) % p for n in range(N + 1)]
        k0, nu = s['k0'], s['nu']
        P1 = -(1 + k0 ** 4) * inv(4 * k0 * k0) % p
        dP = [(n + 1) * P[n + 1] % p for n in range(N)]
        P2 = mul(P, P)
        k2 = mul(k, k)
        checks = [(4 * nu * nu * k0 * k0 + 1) % p == 0, (s['T0'] + nu * k0 * k0) % p == 0, s['P1'] == P1,
                  all(T[n] == 0 for n in range(1, N + 1)),
                  all((dP[n] - P2[n] - (P1 if n == 0 else 0)) % p == 0 for n in range(N)),
                  all((k2[n] - (k0 * k0 if n == 0 else 0) + 4 * P2[n]) % p == 0 for n in range(N + 1))]
        ok += all(checks)
        if not all(checks):
            print('FAIL', s, checks)
print('p %d: %d of %d points satisfy all six relations (orders <= %d)' % (p, ok, len(S), N))
