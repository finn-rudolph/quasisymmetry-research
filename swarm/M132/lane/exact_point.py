"""M132: recognise the 13-adic candidate in Q(sqrt(D)) and print both real embeddings.
Reads lift_p13_<e>.json, finds for each coordinate (k = 1 chart; and the sign-group invariants gam^2, bet^2, gam*bet)
its quadratic minimal polynomial by LLL, checks a common squarefree discriminant D, writes each as a + b sqrt(D) with
a, b rational (the 13-adic sqrt(D) fixed by the lift), and evaluates in both real embeddings.
Usage: python exact_point.py LIFTFILE   -> writes exact_point.json
"""
import json, math, sys
from fractions import Fraction
from pathlib import Path
from flint import fmpz_mat
from sympy import factorint, sqrt_mod
import mpmath as mp

mp.mp.dps = 50
HERE = Path(__file__).resolve().parent
lift = json.loads(open(sys.argv[1]).read())
e = lift['e']
P = min(e, 512)
M = 13 ** P
env = {k: int(v) % M for k, v in zip(lift['names'], lift['x'])}
exprs = ['gam*gam', 'bet*bet', 'gam*bet', 'rho', 'hF', 'hFF', 'omF', 'lFF', 'lGG']


def quad(w):
    B = fmpz_mat([[M, 0, 0], [(-w) % M, 1, 0], [(-w * w) % M, 0, 1]]).lll()
    c, b, a = (int(B[0, j]) for j in range(3))
    if a < 0:
        a, b, c = -a, -b, -c
    return a, b, c


def sqfree(n):
    f = factorint(n)
    s, r = 1, 1
    for q, m in f.items():
        if m % 2:
            s *= int(q)
        r *= int(q) ** (int(m) // 2)
    return s, r


# 13-adic sqrt(D) by Hensel from the first quadratic
res = {}
D = None
for ex in exprs:
    w = eval(ex, {}, env) % M
    a, b, c = quad(w)
    disc = b * b - 4 * a * c
    s, r = sqfree(disc)
    if D is None:
        D = s
    assert s == D, (ex, s, D)
    res[ex] = (a, b, c, r, w)
print('common squarefree discriminant D =', D, factorint(D))
# theta = 13-adic sqrt(D) consistent with gam*gam: w = (-b + eps r theta)/(2a)
t0 = int(sqrt_mod(D, 13))
th = t0
q = 13
while q < M:
    q = min(q * q, M)
    th = (th - (th * th - D) * pow(2 * th, -1, q)) % q
out = {'D': D, 'theta13_mod13': th % 13, 'coords': {}}
for ex in exprs:
    a, b, c, r, w = res[ex]
    found = None
    for eps in (1, -1):
        val = (-b + eps * r * th) * pow(2 * a, -1, M) % M
        if val == w:
            found = eps
    assert found is not None, ex
    A, Bc = Fraction(-b, 2 * a), Fraction(found * r, 2 * a)
    out['coords'][ex] = [str(A), str(Bc), [a, b, c]]
    e1 = mp.mpf(A.numerator) / A.denominator + mp.mpf(Bc.numerator) / Bc.denominator * mp.sqrt(D)
    e2 = mp.mpf(A.numerator) / A.denominator - mp.mpf(Bc.numerator) / Bc.denominator * mp.sqrt(D)
    print('%-8s = %s + %s sqrt(D);  min poly %d x^2 + %d x + %d\n          sigma+: %s   sigma-: %s'
          % (ex, A, Bc, a, b, c, mp.nstr(e1, 20), mp.nstr(e2, 20)))
(HERE / 'exact_point.json').write_text(json.dumps(out, indent=1))
print('13-adic sqrt(D) = %d mod 13 (sigma+ is the embedding where the 13-adic root theta maps to +sqrt(D))' % (th % 13))
