# Last updated 2026-11-19 14:25 by M57
"""Mod-p geometry of the bivariate certificate denominators D_k(h0, g0) (closure step of M57).
For each D (dense array D[a, b] = coefficient of h^a g^b mod P), strip the monomial content h^vh g^vg -> D'.
Prints: degrees, order at the origin, tangent cone, the restrictions D'(h, 0), D'(0, g) and their common roots,
the top forms (points at infinity) and their common roots, for all three and for each pair.
usage: closure_modp.py D1.npz D2.npz D3.npz"""
import sys, itertools
import numpy as np
from math import isqrt
from flint import nmod_poly


def rr(c, P):
    r0, r1, s0, s1 = P, c % P, 0, 1
    B = isqrt(P // 2)
    while r1 > B:
        q = r0 // r1
        r0, r1, s0, s1 = r1, r0 - q * r1, s1, s0 - q * s1
    return '%d/%d' % (r1 * (1 if s1 > 0 else -1), abs(s1)) if abs(s1) <= B else '?'


def load(fn):
    Z = np.load(fn)
    P = int(Z['P'])
    D = Z['D'].astype(np.int64)
    nz = np.argwhere(D != 0)
    vh, vg = int(nz[:, 0].min()), int(nz[:, 1].min())
    D = D[vh:, vg:]
    nz = np.argwhere(D != 0)
    D = D[:nz[:, 0].max() + 1, :nz[:, 1].max() + 1].copy()
    return P, D, (vh, vg)


def info(D, P):
    nz = np.argwhere(D != 0)
    tot = nz.sum(axis=1)
    d, m = int(tot.max()), int(tot.min())
    top = nmod_poly([int(D[a, d - a]) if d - a < D.shape[1] and a < D.shape[0] else 0 for a in range(d + 1)], P)
    low = nmod_poly([int(D[a, m - a]) if 0 <= m - a < D.shape[1] and a < D.shape[0] else 0 for a in range(m + 1)], P)
    gl = nmod_poly([int(x) for x in D[:, 0]], P)       # D'(h, 0)
    hl = nmod_poly([int(x) for x in D[0, :]], P)       # D'(0, g)
    return dict(d=d, m=m, degh=D.shape[0] - 1, degg=D.shape[1] - 1, top=top, low=low, gl=gl, hl=hl, nnz=len(nz))


def fac(f):
    if f.degree() <= 0:
        return []
    return sorted([(g.degree(), e) for g, e in f.factor()[1]])


def roots(f, P):
    out = []
    for g, e in f.factor()[1]:
        if g.degree() == 1:
            c = [int(x) for x in g.coeffs()]
            a = (-c[0] * pow(c[1], -1, P)) % P
            out.append((a, rr(a, P), e))
        else:
            c = [int(x) for x in g.coeffs()]
            inv = pow(c[-1], -1, P)
            out.append(('deg%d' % g.degree(), [rr(x * inv, P) for x in c], e))
    return out


def ordv(f):
    c = [int(x) for x in f.coeffs()]
    return next((i for i, x in enumerate(c) if x), None)


names = sys.argv[1:]
Ds = []
for fn in names:
    P, D, v = load(fn)
    I = info(D, P)
    Ds.append((fn, P, D, I))
    print('%s: P %d, monomial content h^%d g^%d; D\': total degree %d, deg_h %d, deg_g %d, order at origin %d, %d terms'
          % (fn, P, v[0], v[1], I['d'], I['degh'], I['degg'], I['m'], I['nnz']))
    print('   top form (in u = h/g, [u:1:0]): degree in u %d, ord_u %s, factors %s' % (
        I['top'].degree(), ordv(I['top']), fac(I['top'])[:8]))
    print('   tangent cone at 0 (binary form, coefficient of h^a g^(m-a)): degree in h %d, ord_h %s, factors %s' % (
        I['low'].degree(), ordv(I['low']), fac(I['low'])[:8]))
    print('   D\'(h,0): degree %d, ord_h %s; D\'(0,g): degree %d, ord_g %s' % (
        I['gl'].degree(), ordv(I['gl']), I['hl'].degree(), ordv(I['hl'])))
P = Ds[0][1]
for (n1, _, _, I1), (n2, _, _, I2) in itertools.combinations(Ds, 2):
    print('pair %s / %s:' % (n1, n2))
    print('   tangent cones coprime:', int(I1['low'].resultant(I2['low'])) != 0)
    g0 = I1['gl'].gcd(I2['gl'])
    print('   common roots on g = 0 (gcd of D\'(h,0)): degree %d, ord_h %s, roots %s' % (g0.degree(), ordv(g0), roots(g0, P)))
    h0 = I1['hl'].gcd(I2['hl'])
    print('   common roots on h = 0 (gcd of D\'(0,g)): degree %d, ord_g %s, roots %s' % (h0.degree(), ordv(h0), roots(h0, P)))
    t = I1['top'].gcd(I2['top'])
    print('   common points at infinity [u:1:0] (gcd of top forms in u): degree %d, ord_u %s, roots %s' % (
        t.degree(), ordv(t), roots(t, P)))
    # [1:0:0] is on D' iff deg_h D' < total degree
    print('   [1:0:0] on both: %s; [0:1:0] on both: %s' % (I1['degh'] < I1['d'] and I2['degh'] < I2['d'],
                                                         I1['degg'] < I1['d'] and I2['degg'] < I2['d']))
g = Ds[0][3]['gl']
for _, _, _, I in Ds[1:]:
    g = g.gcd(I['gl'])
print('all three: common roots on g = 0:', g.degree(), roots(g, P))
t = Ds[0][3]['top']
for _, _, _, I in Ds[1:]:
    t = t.gcd(I['top'])
print('all three: common points at infinity [u:1:0]:', t.degree(), roots(t, P),
      '; [1:0:0] on all:', all(I['degh'] < I['d'] for _, _, _, I in Ds),
      '; [0:1:0] on all:', all(I['degg'] < I['d'] for _, _, _, I in Ds))
