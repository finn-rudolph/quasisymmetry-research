"""Referee of M94: are CORE10's rows g x monomial(h, s) x M63's F_i?  An independent route to M94 result.md Sec. 3.2.

Input: M63's mod-p identification of CORE10's rows with F1..F4 on the whole stage-9 fibre (536 points) at three
parameter points and three primes (swarm/M63/runs/e5_3_5_7_p65521.txt, e5_2_m3_5_p65519.txt,
swarm/M63/review/e5_fresh_p65497.txt; Singular normal forms of CORE10 against M40's engine).  Those files give
F_i = sum_k M[i][k] core_k (k over core[5], core[6], core[8], core[9]).  We invert M mod p and, for every non-zero
entry core_k = sum_i C[k][i] F_i, search (a, b, c) in [0, 12]^2 x [0, 2] with C[k][i] / (g^c h^a s^b) the same
rational number at all three points (CRT over the three primes, rational reconstruction with |num| < 1e6,
den < 1e3).  Exact mod p (three points), so CLAIM for all (h, g, s).
usage: ref_c10mono.py
"""
from fractions import Fraction
from math import isqrt
pts = [((3, 5, 7), 65521, dict(F1=[0, 0, 389, 0], F2=[-10117, 0, 0, 0], F3=[0, 0, 3890, -20234],
                                 F4=[-20234, -8041, -2436, -29])),
       ((61513, 34525, 11447), 65497, dict(F1=[0, 0, -9724, 0], F2=[2619, 0, 0, 0], F3=[0, 0, -31743, 5238],
                                           F4=[5238, -26974, -14003, -10967])),
       ((2, 65516, 5), 65519, dict(F1=[0, 0, -28457, 0], F2=[-11747, 0, 0, 0], F3=[0, 0, -22494, -23494],
                                   F4=[-23494, -23519, 31408, 13889]))]
CORE = ['core[5]', 'core[6]', 'core[8]', 'core[9]']


def inv_mod(M, p):
    n = len(M)
    A = [[x % p for x in row] + [1 if i == j else 0 for j in range(n)] for i, row in enumerate(M)]
    for c in range(n):
        r = next(r for r in range(c, n) if A[r][c])
        A[c], A[r] = A[r], A[c]
        iv = pow(A[c][c], -1, p)
        A[c] = [x * iv % p for x in A[c]]
        for r in range(n):
            if r != c and A[r][c]:
                f = A[r][c]
                A[r] = [(x - f * y) % p for x, y in zip(A[r], A[c])]
    return [row[n:] for row in A]


def crt(rs, ms):
    x, m = 0, 1
    for r, mi in zip(rs, ms):
        t = ((r - x) * pow(m, -1, mi)) % mi
        x, m = x + m * t, m * mi
    return x % m, m


def ratrec(x, m, N, D):
    a0, a1, b0, b1 = m, x % m, 0, 1
    while a1 > N:
        q = a0 // a1
        a0, a1 = a1, a0 - q * a1
        b0, b1 = b1, b0 - q * b1
    if b1 == 0 or abs(b1) > D:
        return None
    f = Fraction(a1, b1)
    return f if (f.numerator - x * f.denominator) % m == 0 else None


C = {}
for (h, g, s), p, D in pts:
    M = [D['F%d' % i] for i in range(1, 5)]
    Mi = inv_mod(M, p)
    for k in range(4):
        for i in range(4):
            C.setdefault((k, i), []).append((Mi[k][i] % p, h, g, s, p))
print('# core_k = sum_i C[k][i] F_i (M63 identification, exact mod p at three points); C[k][i] = const g^c h^a s^b ?')
for (k, i), vals in sorted(C.items()):
    if all(v[0] == 0 for v in vals):
        continue
    hits = []
    for ec in range(3):
        for ea in range(13):
            for eb in range(13):
                rs = [c * pow(pow(h, ea, p) * pow(g, ec, p) * pow(s, eb, p) % p, -1, p) % p for c, h, g, s, p in vals]
                x, m = crt(rs, [v[4] for v in vals])
                f = ratrec(x, m, 10 ** 6, 10 ** 3)
                if f is not None:
                    hits.append('%s g^%d h^%d s^%d' % (f, ec, ea, eb))
    print('%s: coefficient of F%d = %s' % (CORE[k], i + 1, ' | '.join(hits) if hits else 'no single monomial g^c h^a s^b (c <= 2, a, b <= 12)'))
