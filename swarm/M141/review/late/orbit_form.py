"""M141 late referee: orbit structure of census points mod p (Taylor coefficients up to order < p).
Tests (a) P' = P^2 + P1 (Riccati), (b) kappa^m in span{1, P, ..., P^d} for m = 2, -2, 4, -4, (c) T constant.
Usage: orbit_form.py p file.json [n]
"""
import json
import sys
from math import factorial
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lane'))
import field  # noqa: E402

p = int(sys.argv[1])
S = json.load(open(sys.argv[2]))['survivors'][:int(sys.argv[3]) if len(sys.argv) > 3 else 8]
F = field.Field(p)
N = p - 1
keys = ['k0', 'P1', 'T0', 'nu', 'b20', 'b02', 'I2', 'pp', 'c30', 'c12', 'j2', 'I4']
b = np.array([[s[k] for k in keys] for s in S], dtype=np.int64)
C = {k: b[:, keys.index(k)] for k in field.CONST}
xi, K, PP, TT = F.run(b[:, 0], b[:, 1], b[:, 2], C, N)
inv = lambda a: pow(int(a) % p, -1, p)
tay = lambda H, j: [int(H[n, j]) * inv(factorial(n)) % p for n in range(N + 1)]


def mul(a, c):
    return [sum(a[i] * c[n - i] for i in range(n + 1)) % p for n in range(N + 1)]


def inv_series(a):
    out = [inv(a[0])] + [0] * N
    for n in range(1, N + 1):
        out[n] = -inv(a[0]) * sum(a[i] * out[n - i] for i in range(1, n + 1)) % p
    return out


def in_span(target, basis):
    """is target (series) a linear combination of basis series (mod p, coefficients up to order N)?"""
    M = [[basis[j][n] for j in range(len(basis))] + [target[n]] for n in range(N + 1)]
    r = 0
    cols = len(basis)
    for c in range(cols + 1):
        piv = next((i for i in range(r, len(M)) if M[i][c] % p), None)
        if piv is None:
            continue
        if c == cols:
            return False
        M[r], M[piv] = M[piv], M[r]
        iv = inv(M[r][c])
        M[r] = [x * iv % p for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] % p:
                f = M[i][c]
                M[i] = [(x - f * y) % p for x, y in zip(M[i], M[r])]
        r += 1
    return True


for j, s in enumerate(S):
    k, P, T = tay(K, j), tay(PP, j), tay(TT, j)
    dP = [(n + 1) * P[n + 1] % p for n in range(N)] + [0]
    P2 = mul(P, P)
    ric = all((dP[n] - P2[n] - (s['P1'] if n == 0 else 0)) % p == 0 for n in range(N - 1))
    k2 = mul(k, k)
    pw = {'k^2': k2, 'k^-2': inv_series(k2), 'k^4': mul(k2, k2), 'k^-4': inv_series(mul(k2, k2))}
    powsP = [[1] + [0] * N]
    for d in range(6):
        powsP.append(mul(powsP[-1], P))
    res = {}
    for name, ser in pw.items():
        deg = next((d for d in range(1, 6) if in_span(ser, powsP[:d + 1])), None)
        res[name] = deg
    tconst = all(T[n] == 0 for n in range(1, N + 1))
    print('k0 %2d nu %2d T0 %2d I2 %2d P1 %2d: Riccati P\' = P^2 + P1: %s; T const: %s; degree in P of %s' % (
        s['k0'], s['nu'], s['T0'], s['I2'], s['P1'], ric, tconst, res))
