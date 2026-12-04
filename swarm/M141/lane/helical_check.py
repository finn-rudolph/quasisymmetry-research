"""M141: is the third residual of helical_solve.py zero on {R0 = R3 = 0}?  Exact mod a large prime q at random points:
k0, nu, pp random; I2 from R0 (linear); T0 from R3 (quadratic, when its discriminant is a square mod q); then the
7 x 5 augmented lam-system must have rank 4 (the residual row dependent). Also records C at the points (non-Killing
iff C != 0) and the vacuum slice (I2 = pp = 0, I4 from the solution).
"""
import json
import random
import sys
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
sys.argv = sys.argv[:1]
exec(open(HERE / 'helical_solve.py').read().split("print('lam-system")[0])   # builds A, b, sb, lam (no output)
q = 1000000007
rng = random.Random(11)
R0 = 13 * I2 * k0**2 - 14 * T0 * k0**2 - 37 * nu
R3 = (-36 * I2**2 * k0**4 - 30 * I2 * T0 * k0**4 + 171 * I2 * k0**2 * nu + 78 * T0**2 * k0**4 + 52 * T0 * k0**2 * nu
      + 7 * k0**6 - 25 * k0**4 * nu**2 - 227 * nu**2)
Mfull = A.row_join(b)
f = sp.lambdify((k0, T0, nu, I2, pp), Mfull, 'sympy')


def rank_mod(M):
    M = [[int(v) % q for v in row] for row in M]
    r = 0
    for c in range(len(M[0])):
        piv = next((i for i in range(r, len(M)) if M[i][c]), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        iv = pow(M[r][c], -1, q)
        M[r] = [v * iv % q for v in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                fct = M[i][c]
                M[i] = [(a - fct * b_) % q for a, b_ in zip(M[i], M[r])]
        r += 1
    return r


def tonum(e):
    e = sp.nsimplify(e) if not isinstance(e, sp.Rational) else e
    n, d = sp.fraction(sp.Rational(e))
    return int(n) % q * pow(int(d) % q, -1, q) % q


npts = 0
out = []
while npts < 6:
    kv, nv, pv = (rng.randrange(1, 1000) for _ in range(3))
    I2v = sp.Rational(14 * 1 * kv**2, 1)  # placeholder, replaced below
    # I2 from R0 over Q: I2 = (14 T0 k0^2 + 37 nu)/(13 k0^2); substitute into R3 -> quadratic in T0 over Q
    Tsym = sp.Symbol('t')
    I2expr = (14 * Tsym * kv**2 + 37 * nv) / (13 * kv**2)
    quad = sp.Poly(sp.expand(R3.subs({k0: kv, nu: nv, I2: I2expr, T0: Tsym}) * 169), Tsym)
    a2, a1, a0 = [int(c) for c in quad.all_coeffs()] if quad.degree() == 2 else (0, 0, 0)
    if a2 % q == 0:
        continue
    disc = (a1 * a1 - 4 * a2 * a0) % q
    if pow(disc, (q - 1) // 2, q) != 1:
        continue
    sq = pow(disc, (q + 1) // 4, q)
    Tv = (-a1 + sq) * pow(2 * a2, -1, q) % q
    I2v = (14 * Tv * kv * kv + 37 * nv) * pow(13 * kv * kv, -1, q) % q
    # evaluate the augmented matrix mod q: substitute integers, entries are polynomials (numerators)
    sub = {k0: kv, T0: Tv, nu: nv, I2: I2v, pp: pv}
    Mn = [[tonum(sp.expand(Mfull[i, j].subs(sub))) for j in range(5)] for i in range(Mfull.rows)]
    rA = rank_mod([row[:4] for row in Mn])
    rM = rank_mod(Mn)
    Cv = (nv * nv - nv * nv * pow(kv, -4, q) + 2 * Tv * nv * pow(kv * kv, -1, q)) % q
    print('point k0=%d nu=%d pp=%d T0=%d I2=%d: rank lam-matrix %d, augmented %d (consistent: %s); C = %d'
          % (kv, nv, pv, Tv, I2v, rA, rM, rA == rM, Cv), flush=True)
    npts += 1
