"""M141: random points of the 3-dim helical-axis family (helical_solve.py: R0 = R3 = 0) mod a prime q, as census
coordinates (survivors JSON), for level5.py and the census cross-check. k0, nu, pp random; I2 from R0; T0 from R3;
b20, b02 from T2; lam from the lam-system; P1 = C.
Usage: helical_points.py q n out.json
"""
import json
import random
import sys
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
q, n, outf = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
sys.argv = sys.argv[:1]
exec(open(HERE / 'helical_solve.py').read().split("print('lam-system")[0])
R3 = (-36 * I2**2 * k0**4 - 30 * I2 * T0 * k0**4 + 171 * I2 * k0**2 * nu + 78 * T0**2 * k0**4 + 52 * T0 * k0**2 * nu
      + 7 * k0**6 - 25 * k0**4 * nu**2 - 227 * nu**2)
rng = random.Random(5)


def md(e):
    nn, dd = sp.fraction(sp.Rational(e))
    return int(nn) % q * pow(int(dd) % q, -1, q) % q


pts = []
while len(pts) < n:
    kv, nv, pv = rng.randrange(1, q), rng.randrange(1, q), rng.randrange(q)
    t = sp.Symbol('t')
    I2e = (14 * t * kv**2 + 37 * nv) / (13 * kv**2)
    co = [int(c) for c in sp.Poly(sp.expand(R3.subs({k0: kv, nu: nv, I2: I2e, T0: t}) * 169), t).all_coeffs()]
    a2, a1, a0 = co
    disc = (a1 * a1 - 4 * a2 * a0) % q
    if a2 % q == 0 or pow(disc, (q - 1) // 2, q) != 1:
        continue
    sq = next(s for s in range(q) if s * s % q == disc) if q < 100000 else pow(disc, (q + 1) // 4, q)
    Tv = (-a1 + sq) * pow(2 * a2, -1, q) % q
    if Tv == 0:
        continue
    I2v = (14 * Tv * kv * kv + 37 * nv) * pow(13 * kv * kv, -1, q) % q
    sub = {k0: kv, T0: Tv, nu: nv, I2: I2v, pp: pv}
    bvals = {str(k): md(sp.expand(v.subs(sub))) for k, v in sb.items()}
    Mn = [[md(sp.expand(A[i, j].subs(sub))) for j in range(4)] + [md(sp.expand(b[i].subs(sub)))] for i in range(A.rows)]
    # solve the lam-system mod q
    M = [row[:] for row in Mn]
    r = 0
    piv = []
    for c in range(4):
        pr = next((i for i in range(r, len(M)) if M[i][c]), None)
        if pr is None:
            continue
        M[r], M[pr] = M[pr], M[r]
        iv = pow(M[r][c], -1, q)
        M[r] = [v * iv % q for v in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                f_ = M[i][c]
                M[i] = [(a - f_ * bb) % q for a, bb in zip(M[i], M[r])]
        piv.append(c)
        r += 1
    assert r == 4 and all(M[i][4] == 0 for i in range(4, len(M))), 'lam-system inconsistent'
    lamv = [(-M[i][4]) % q for i in range(4)]
    Cv = (nv * nv - nv * nv * pow(kv, -4, q) + 2 * Tv * nv * pow(kv * kv, -1, q)) % q
    pts.append({'k0': kv, 'P1': Cv, 'T0': Tv, 'nu': nv, 'b20': bvals['b20'], 'b02': bvals['b02'], 'I2': I2v,
                'pp': pv, 'c30': lamv[0], 'c12': lamv[1], 'j2': lamv[2], 'I4': lamv[3]})
Path(outf).write_text(json.dumps({'survivors': pts}))
print(len(pts), 'helical-family points mod', q)
