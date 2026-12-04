"""M141: all F_p-points of the helical-axis family on the census domain (k0, nu, T0 != 0), p >= 5, as survivors JSON
(the census's positive control and classifier). Mod p (p not 2, 3) the 4 x 4 lam-minor (det -2^20 3^9 T0^8 k0^94
nu^18) is invertible, so the family mod p is {the three bordered 5 x 5 minors vanish} (helical_exact.py), b20, b02
from T2 (det 12 k0^16 nu^2), lam from the minor; P1 = C, P3 = 2 C^2, P5 = 16 C^3 (P = sqrt(C) tan(sqrt(C) s)).
Non-Killing iff C != 0.  Usage: helical_enum.py p out.json
"""
import json
import sys
from pathlib import Path
import numpy as np
import sympy as sp
from flint import fmpq_mpoly_ctx, Ordering, fmpq

HERE = Path(__file__).resolve().parent
p, outf = int(sys.argv[1]), sys.argv[2]
sys.argv = sys.argv[:1]
exec(open(HERE / 'helical_solve.py').read().split("print('lam-system")[0])
ctx = fmpq_mpoly_ctx.get(['k0', 'T0', 'nu', 'I2', 'pp'], Ordering.lex)
syms = (k0, T0, nu, I2, pp)


def conv(e):
    e = sp.expand(e)
    if e == 0:
        return ctx.from_dict({(0, 0, 0, 0, 0): fmpq(0)})
    P = sp.Poly(e, *syms)
    return ctx.from_dict({m: fmpq(int(sp.fraction(c)[0]), int(sp.fraction(c)[1])) for m, c in P.terms()})


def det(m):
    if len(m) == 1:
        return m[0][0]
    s = m[0][0] * 0
    for j in range(len(m)):
        if not m[0][j].is_zero():
            s = s + m[0][j] * det([row[:j] + row[j + 1:] for row in m[1:]]) * (1 if j % 2 == 0 else -1)
    return s


def modval(poly, vals):
    """poly (fmpq_mpoly) at integer arrays vals (k0, T0, nu, I2, pp), mod p, vectorised."""
    out = np.zeros(len(vals[0]), dtype=np.int64)
    for m, c in poly.to_dict().items():
        t = np.full(len(vals[0]), int(c.p) % p * pow(int(c.q), -1, p) % p, dtype=np.int64)
        for v, e in zip(vals, m):
            if e:
                t = t * pow_mod(v, e) % p
        out = (out + t) % p
    return out


def pow_mod(v, e):
    r = np.ones_like(v)
    b = v % p
    while e:
        if e & 1:
            r = r * b % p
        b = b * b % p
        e >>= 1
    return r


Mfull = A.row_join(b)
idx = [1, 2, 4, 5]
Mq = [[conv(Mfull[i, j]) for j in range(5)] for i in range(Mfull.rows)]
minors = [det([Mq[i] for i in idx + [extra]]) for extra in (0, 3, 6)]
print('minor degrees in pp:', [m.degrees()[4] for m in minors])
K, Nn, T, I = np.meshgrid(np.arange(1, p), np.arange(1, p), np.arange(1, p), np.arange(p), indexing='ij')
K, Nn, T, I = K.ravel(), Nn.ravel(), T.ravel(), I.ravel()
ok = np.ones(len(K), bool)
for mi in minors:
    assert mi.degrees()[4] == 0
    ok &= modval(mi, (K, T, Nn, I, np.zeros_like(K))) == 0
K, Nn, T, I = K[ok], Nn[ok], T[ok], I[ok]
print('p = %d: %d (k0, nu, T0, I2) on the family; times p values of pp' % (p, len(K)), flush=True)
# b20, b02 as rational functions: numerator / denominator polynomials
bnum = {str(s): conv(sp.fraction(sp.together(v))[0]) for s, v in sb.items()}
bden = {str(s): conv(sp.fraction(sp.together(v))[1]) for s, v in sb.items()}
pts = []
for pv in range(p):
    PPa = np.full(len(K), pv)
    vals = (K, T, Nn, I, PPa)
    bv = {s: modval(bnum[s], vals) * pow_mod(modval(bden[s], vals), p - 2) % p for s in bnum}
    M4 = np.array([[modval(Mq[i][j], vals) for j in range(5)] for i in idx])   # 4 x 5 x n
    for n in range(len(K)):
        a = [[int(M4[i, j, n]) for j in range(5)] for i in range(4)]
        # solve a[:, :4] lam = -a[:, 4] mod p
        for c in range(4):
            r = next(i for i in range(c, 4) if a[i][c] % p)
            a[c], a[r] = a[r], a[c]
            iv = pow(a[c][c], -1, p)
            a[c] = [x * iv % p for x in a[c]]
            for i in range(4):
                if i != c and a[i][c]:
                    f_ = a[i][c]
                    a[i] = [(x - f_ * y) % p for x, y in zip(a[i], a[c])]
        lamv = [(-a[i][4]) % p for i in range(4)]
        kv, nv, tv = int(K[n]), int(Nn[n]), int(T[n])
        Cv = (nv * nv - nv * nv * pow(kv, -4, p) + 2 * tv * nv * pow(kv * kv, -1, p)) % p
        pts.append({'k0': kv, 'T0': tv, 'nu': nv, 'P1': Cv, 'P3': 2 * Cv * Cv % p, 'b20': int(bv['b20'][n]),
                    'b02': int(bv['b02'][n]), 'I2': int(I[n]), 'pp': pv, 'c30': lamv[0], 'c12': lamv[1],
                    'j2': lamv[2], 'I4': lamv[3], 'P5': 16 * Cv ** 3 % p, 'killing': Cv == 0})
Path(outf).write_text(json.dumps({'p': p, 'survivors': pts}))
print('%d helical points mod %d (%d non-Killing) -> %s' % (len(pts), p, sum(not q['killing'] for q in pts), outf))
