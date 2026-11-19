import sys, numpy as np, itertools
from math import isqrt
from flint import nmod_poly
def rr(c, P):
    r0, r1, s0, s1 = P, c % P, 0, 1
    B = isqrt(P // 2)
    while r1 > B:
        q = r0 // r1; r0, r1, s0, s1 = r1, r0 - q*r1, s1, s0 - q*s1
    return '%d/%d' % (r1 * (1 if s1 > 0 else -1), abs(s1)) if abs(s1) <= B else '?'
Rs = {}
for f in sys.argv[1:]:
    Z = np.load(f); P = int(Z['P']); Rs[f] = nmod_poly([int(c) for c in Z['R']], P)
for a, b in itertools.combinations(Rs, 2):
    g = Rs[a].gcd(Rs[b])
    fac = g.factor()[1]
    print(a, b, 'gcd degree', g.degree(), [(f.degree(), e) for f, e in fac])
    for f, e in fac:
        if 1 < f.degree() <= 4:
            c = [int(x) for x in f.coeffs()]; inv = pow(c[-1], -1, P)
            print('   factor', [rr(x * inv, P) for x in c], 'mult', e)
