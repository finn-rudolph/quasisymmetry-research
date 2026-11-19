# Last updated 2026-11-19 15:29 by M57
"""Second, independently written check of the exact data of Lemma C (theorem.md 3.2) for the pair A = D'_degasc,
B = D'_nat (no code shared with exact_geom.py / origin_exact.py; plain Python integers and Fractions):
 (i)   the coefficients of h^161 in A and h^223 in B are non-zero and A, B have no term of larger total degree;
 (ii)  origin: every support point lies on or above the claimed Newton polygons (half-planes of the edges), the vertices
       are in the support; the branch-sum bound sum_(edges E of A) len_h(E) * min_(supp B)(mu_E a + b) = 2407 (mu_E the
       g-order of the h-roots of the edge); the (1,3)-face polynomials vanish at tau = 64/3; the strict transforms in
       the chart g = h^3 s at (0, 64/3) have zero constant and h-linear coefficients, non-zero sigma- and h^2-coefficients
       (local Newton polygon (0,1)-(2,0) for both; local bound min(2*1, 1*2) = 2);
 (iii) q4 = 32 h^4 - 16 h^2 - 3: q4^2 | A(h, 0), B(h, 0) and q4 | [g^1]A, [g^1]B (pseudo-division by q4 over Q);
 (iv)  min over the support of d + a - b (weights (2, 1) at [0:1:0]) = 78 (A) and 112 (B).
usage: lemma_c_check2.py CERT_degasc.json CERT_nat.json"""
import sys, json
from fractions import Fraction
from math import comb

sys.set_int_max_str_digits(0)


def read(fn):
    c = json.load(open(fn))
    T = {}
    for a, b, v in c['D']:
        T[(int(a), int(b))] = int(v)
    ma = min(a for a, b in T)
    mb = min(b for a, b in T)
    return {(a - ma, b - mb): v for (a, b), v in T.items()}


def polydiv_rem(num, den):
    """remainder of num by den over Q (lists of Fractions, low to high)"""
    r = [Fraction(x) for x in num]
    d = len(den) - 1
    while len(r) - 1 >= d and any(r):
        while r and r[-1] == 0:
            r.pop()
        if len(r) - 1 < d:
            break
        q = r[-1] / den[-1]
        s = len(r) - 1 - d
        for i, c in enumerate(den):
            r[s + i] -= q * c
        r.pop()
    return r


def mult_q4(coeffs):
    q4 = [Fraction(-3), 0, Fraction(-16), 0, Fraction(32)]
    k, cur = 0, [Fraction(x) for x in coeffs]
    while any(cur):
        rem = polydiv_rem(cur, q4)
        if any(rem):
            break
        # exact quotient by long division
        r = list(cur)
        quo = [Fraction(0)] * (len(r) - 4)
        for s in range(len(r) - 5, -1, -1):
            quo[s] = r[s + 4] / q4[4]
            for i, c in enumerate(q4):
                r[s + i] -= quo[s] * c
        cur = quo
        k += 1
    return k


A, B = read(sys.argv[1]), read(sys.argv[2])
ok = True
# (i)
for nm, F, d in (('A', A, 161), ('B', B, 223)):
    top = max(a + b for a, b in F)
    good = top == d and F.get((d, 0), 0) != 0
    ok &= good
    print('(i) %s: total degree %d, coefficient of h^%d non-zero: %s' % (nm, top, d, good))
# (ii) Newton polygons: claimed vertices, check support above every edge line
claims = {'A': [(0, 37), (27, 10), (31, 8), (52, 1), (57, 0)], 'B': [(0, 57), (39, 18), (47, 14), (80, 3), (90, 1), (97, 0)]}
for nm, F in (('A', A), ('B', B)):
    V = claims[nm]
    inv = all(v in F for v in V)
    above = True
    for (x1, y1), (x2, y2) in zip(V, V[1:]):
        # line through the edge: (y1 - y2) a + (x2 - x1) b >= (y1 - y2) x1 + (x2 - x1) y1 for all support points
        wa, wb = y1 - y2, x2 - x1
        lev = wa * x1 + wb * y1
        above &= all(wa * a + wb * b >= lev for a, b in F)
    ok &= inv and above
    print('(ii) %s: claimed vertices in the support: %s; every support point on or above every edge line: %s' % (nm, inv, above))
VA = claims['A']
bound = Fraction(0)
for (x1, y1), (x2, y2) in zip(VA, VA[1:]):
    mu = Fraction(y1 - y2, x2 - x1)                     # h-roots h ~ g^mu, len_h = x2 - x1 of them
    bound += (x2 - x1) * min(mu * a + b for a, b in B)
print('(ii) branch-sum bound over the edges of A against B: %s (expected 2407)' % bound)
ok &= bound == 2407
tau = Fraction(64, 3)
for nm, F in (('A', A), ('B', B)):
    w = min(a + 3 * b for a, b in F)
    face = sum(v * tau ** b for (a, b), v in F.items() if a + 3 * b == w)

    def coef(i, j):
        # coefficient of h^i sigma^j in F(h, h^3 (sigma + tau)) / h^w
        return sum(v * comb(b, j) * tau ** (b - j) for (a, b), v in F.items() if a + 3 * b - w == i and b >= j)
    c00, c10, c01, c20 = coef(0, 0), coef(1, 0), coef(0, 1), coef(2, 0)
    good = face == 0 and c00 == 0 and c10 == 0 and c01 != 0 and c20 != 0
    ok &= good
    print('(ii) %s: (1,3)-weighted order %d; face polynomial at 64/3 = %s; strict transform at (0, 64/3): c00 = %s, '
          'c10 = %s, c01 != 0: %s, c20 != 0: %s -> local polygon (0,1)-(2,0): %s' % (
              nm, w, face, c00, c10, c01 != 0, c20 != 0, good))
print('(ii) lower bound at the origin: 2407 + min(2*1, 1*2) = 2409')
# (iii)
for nm, F in (('A', A), ('B', B)):
    d = max(a for a, b in F)
    g0 = [F.get((a, 0), 0) for a in range(d + 1)]
    g1 = [F.get((a, 1), 0) for a in range(d + 1)]
    k0, k1 = mult_q4(g0), mult_q4(g1)
    ok &= k0 >= 2 and k1 >= 1
    print('(iii) %s: q4 multiplicity in F(h, 0): %d, in [g^1]F: %d' % (nm, k0, k1))
# (iv)
for nm, F, d, exp in (('A', A, 161, 78), ('B', B, 223, 112)):
    wo = min(d + a - b for a, b in F)
    ok &= wo == exp
    print('(iv) %s: weighted order at [0:1:0] = %d (expected %d)' % (nm, wo, exp))
print('RESULT (Lemma C exact data, second checker): %s' % ('ALL CONFIRMED' if ok else 'MISMATCH'))
