"""M43: the boundary branch through O* tangent to a = 0 (a = S2): at sigma = 0 solve psi_3(0, a, b) = 0 by
a = b^2 A(b) (Newton in A), check psi_1, psi_2 on it, then the transverse structure near it:
alpha_i(b) = d psi_i / d at, beta_i(b) = d psi_i / d sigma at (sigma, at) = 0, a = b^2 A(b) + at; minors
m_ij = alpha_i beta_j - alpha_j beta_i (leading orders in b).  Exact at a rational p.  usage: branch0.py h,g,s T"""
import sys, os, time
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from ostar import local
t0 = time.time()
pt = tuple(Fraction(v) for v in sys.argv[1].split(','))
T = int(sys.argv[2]) if len(sys.argv) > 2 else 10
L = local(pt, T)
psi = L['psi']
N = T            # b-order kept


def ser_mul(x, y):
    z = [Fraction(0)] * (N + 1)
    for i, xi in enumerate(x):
        if xi:
            for j in range(N + 1 - i):
                z[i + j] += xi * y[j]
    return z


def ev(ps, A, sg_pow=0, at_pow=0):
    """coefficient series (in b) of sigma^sg_pow at^at_pow in psi(sigma, b^2 A(b) + at, b), truncated at b^N"""
    out = [Fraction(0)] * (N + 1)
    from math import comb
    for (k, l, m), c in ps.items():
        if k != sg_pow or l < at_pow:
            continue
        # a^l = (b^2 A + at)^l -> coefficient of at^at_pow: comb(l, at_pow) (b^2 A)^(l - at_pow)
        r = l - at_pow
        if 2 * r + m > N:
            continue
        s = [Fraction(0)] * (N + 1); s[0] = Fraction(1)
        for _ in range(r):
            s = ser_mul(s, [Fraction(0), Fraction(0)] + A[:N - 1])
        cf = c * comb(l, at_pow)
        for i in range(N + 1 - m):
            out[i + m] += cf * s[i]
    return out


# Newton for A(b): psi_3(0, b^2 A, b) = b^5 (..): solve coefficient by coefficient
A = [Fraction(0)] * (N + 1)
lead = None
for it in range(N):
    s = ev(psi[2], A)
    # find first nonzero coefficient beyond the structural factor
    nz = [i for i, v in enumerate(s) if v != 0]
    if not nz:
        break
    i0 = nz[0]
    # derivative w.r.t. A_j shifts: d/dA_j of psi_3(0, b^2 A, b) has leading b^(5 + j)? use finite approach:
    j = i0 - 5
    if j < 0 or j > N - 6:
        break
    # linear coefficient: d psi_3 / d a at (0, 0, b) leading term (b^3 coefficient) times b^2 b^j
    dpa = ev(psi[2], [Fraction(0)] * (N + 1), 0, 1)       # d psi_3/da at a = 0: series in b
    lead = next(i for i, v in enumerate(dpa) if v != 0)
    assert lead == 3, ('unexpected order of d psi_3 / da', lead, dpa[:6])
    A[j] -= s[i0] / dpa[3]
s3 = ev(psi[2], A)
print('p', [str(v) for v in pt], 'T', T, '%.1fs' % (time.time() - t0))
print('A(b) =', [str(x) for x in A[:N - 5]])
for i in range(3):
    s = ev(psi[i], A)
    nz = [k for k, v in enumerate(s) if v != 0]
    print('psi_%d on the branch: first nonzero b-order %s (truncation N=%d)' % (i + 1, nz[0] if nz else None, N))
alpha = [ev(psi[i], A, 0, 1) for i in range(3)]
beta = [ev(psi[i], A, 1, 0) for i in range(3)]
for i in range(3):
    oa = next((k for k, v in enumerate(alpha[i]) if v), None); ob = next((k for k, v in enumerate(beta[i]) if v), None)
    print('alpha_%d: order %s lead %s | beta_%d: order %s lead %s' % (i + 1, oa, alpha[i][oa] if oa is not None else None, i + 1, ob, beta[i][ob] if ob is not None else None))
for (i, j) in ((0, 1), (0, 2), (1, 2)):
    m = [x - y for x, y in zip(ser_mul(alpha[i], beta[j]), ser_mul(alpha[j], beta[i]))]
    om = next((k for k, v in enumerate(m) if v), None)
    print('minor m_%d%d: order %s, coefficients %s' % (i + 1, j + 1, om, [str(v) for v in m[om:om + 3]] if om is not None else None))
