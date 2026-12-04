"""Referee cross-check of inverse/sampled_centres.md with the referee Cartesian engine (review/core/vjet.py) and
own Cauchy-Kowalevski solver. Formula (1) (checked separately): J_L nullity = 4L - 1 + dim V_(L-1)(B).
(a) hyperboloidal model psi_h = (1 - T)/2, T = sqrt(4 Z^2 - 2 R^2), Z = z - 3/2, I = 1, at (2, 7/240), (2, 9/380):
    expected J nullities 59, 74, 89 at L = 9, 12, 15.
(b) witness (2, 1/200): psi(2, z) = z - 1/200, psi_R(2, z) = 1, GS with I = 1, P'(psi) = -6 (1 - 2 psi)^-3:
    expected nullity 58 at L = 9; G = 23/4, (dF ^ dG)(d_R, d_z) = 414 (exact, sympy)."""
import sys, json, time
from fractions import Fraction as Fr
import numpy as np
sys.path.insert(0, 'swarm/X79/review/core'); sys.path.insert(0, 'swarm/X18')
from vjet import Ring, dims
from seeds import scalar


def sqrt_ser(R, a, s0):
    """square root of series a with sqrt(a(0)) = s0 (given mod p)"""
    p = R.p
    assert (s0 * s0 - a[0]) % p == 0
    s = R.const(s0); inv2 = pow(2, -1, p)
    for _ in range(7):
        s = ((s + R.mul(a, R.inv(s))) * inv2) % p
    assert (R.mul(s, s) == a % p).all()
    return s


def model_B(R, zc, T0):
    p = R.p
    X = R.var(0, 2); Y = R.var(1); Zs = R.var(2, scalar(Fr(zc) - Fr(3, 2), p))
    q = (R.mul(X, X) + R.mul(Y, Y)) % p
    T = sqrt_ser(R, (4 * R.mul(Zs, Zs) - 2 * q) % p, scalar(T0, p))
    # direction of B = psi_z (X,Y,0)/q + (-Y,X,0)/q - (psi_R/R) e_z, psi_z = -2Z/T, psi_R/R = 1/T; times q T:
    return [(-2 * R.mul(Zs, X) - R.mul(T, Y)) % p, (-2 * R.mul(Zs, Y) + R.mul(T, X)) % p, (-q) % p]


def m2(a, b, N, p):
    out = np.zeros_like(a)
    for i1 in range(N + 1):
        for j1 in range(N + 1 - i1):
            v = int(a[i1, j1])
            if v:
                for i2 in range(N + 1 - i1 - j1):
                    row = b[i2, :N + 1 - i1 - j1 - i2]
                    out[i1 + i2, j1:j1 + len(row)] = (out[i1 + i2, j1:j1 + len(row)] + v * row) % p
    return out


def witness_psi(M, p):
    """2D jet of psi at (R, z) = (2, 1/200), x = R - 2, y = z - z*, through degree M (mod p)"""
    psi = np.zeros((M + 1, M + 1), dtype=np.int64); psi[0, 1] = 1; psi[1, 0] = 1
    Rinv = np.zeros_like(psi)
    for i in range(M + 1):
        Rinv[i, 0] = scalar(Fr((-1) ** i, 2 ** (i + 1)), p)
    R2 = np.zeros_like(psi); R2[0, 0] = 4; R2[1, 0] = 4; R2[2, 0] = 1
    for i in range(M - 1):
        # slope = -P'(psi) = 6 (1 - 2 psi)^-3 = sum_k 6 C(k+2,2) (2 psi)^k
        slope = np.zeros_like(psi); pw = np.zeros_like(psi); pw[0, 0] = 1
        for k in range(M + 1):
            slope = (slope + 6 * (k + 2) * (k + 1) // 2 * pw) % p
            pw = m2(pw, (2 * psi) % p, M, p)
        px = np.zeros_like(psi); pyy = np.zeros_like(psi)
        for a in range(1, M + 1): px[a - 1, :] = a * psi[a, :] % p
        for b in range(2, M + 1): pyy[:, b - 2] = b * (b - 1) * psi[:, b] % p
        rhs = (m2(Rinv, px, M, p) - pyy + m2(R2, slope, M, p)) % p
        for j in range(M - i - 1):
            psi[i + 2, j] = rhs[i, j] * pow((i + 1) * (i + 2), -1, p) % p
    return psi


def witness_B(R, p):
    M = R.N + 2
    psi = witness_psi(M, p)
    px = np.zeros_like(psi); pz = np.zeros_like(psi)
    for a in range(1, M + 1): px[a - 1, :] = a * psi[a, :] % p
    for b in range(1, M + 1): pz[:, b - 1] = b * psi[:, b] % p
    X = R.var(0, 2); Y = R.var(1); Z = R.var(2)
    q = (R.mul(X, X) + R.mul(Y, Y)) % p
    s = sqrt_ser(R, q, 2)
    xr = s.copy(); xr[0] = (xr[0] - 2) % p
    xp = [R.const(1)]; zp = [R.const(1)]
    for _ in range(R.N + 1):
        xp.append(R.mul(xp[-1], xr)); zp.append(R.mul(zp[-1], Z))

    def cart(g):
        out = R.zero()
        for i in range(R.N + 1):
            for j in range(R.N + 1 - i):
                if g[i, j]:
                    out = (out + int(g[i, j]) * R.mul(xp[i], zp[j])) % p
        return out
    PR, PZ = cart(px), cart(pz)
    # R^2 B = psi_z (X,Y,0) + (-Y,X,0) - R psi_R e_z
    return [(R.mul(PZ, X) - Y) % p, (R.mul(PZ, Y) + X) % p, (-R.mul(s, PR)) % p]


if __name__ == '__main__':
    for p in (40009, 40031):
        for L in (9, 12, 15):
            for zc, T0 in (('7/240', Fr(97, 120)), ('9/380', None)):
                if T0 is None:
                    Zc = Fr(9, 380) - Fr(3, 2); T2 = 4 * Zc * Zc - 8
                    from math import isqrt
                    T0 = Fr(isqrt(T2.numerator), isqrt(T2.denominator)); assert T0 * T0 == T2
                t = time.time(); R = Ring(L - 1, p)
                d = dims(model_B(R, zc, T0), R, L - 1)
                print(json.dumps(dict(case='model', z=zc, T=str(T0), p=p, L=L, nullity=4 * L - 1 + d['dimV'],
                                      regular=5 * L + 13, sec=round(time.time() - t, 1))), flush=True)
        t = time.time(); R = Ring(8, p)
        d = dims(witness_B(R, p), R, 8)
        print(json.dumps(dict(case='witness z=1/200', p=p, L=9, nullity=35 + d['dimV'], regular=58,
                              sec=round(time.time() - t, 1))), flush=True)
    # exact guards at the witness with sympy (own symbolic CK to degree 4)
    import sympy as sp
    x, y = sp.symbols('x y'); Rr = 2 + x
    psi = x + y
    for it in range(5):
        Pp = -6 * (1 - 2 * psi) ** -3
        rhs = sp.diff(psi, x) / Rr - sp.diff(psi, y, 2) - Rr ** 2 * Pp
        ser = sp.series(sp.series(rhs, x, 0, 5).removeO(), y, 0, 5).removeO()
        poly = sp.Poly(sp.expand(ser), x, y)
        add = 0
        for (i, j), c in poly.terms():
            if i == it and i + j + 2 <= 5:
                add += c / ((i + 1) * (i + 2)) * x ** (i + 2) * y ** j
        psi = psi + add
    F = (1 + sp.diff(psi, x) ** 2 + sp.diff(psi, y) ** 2) / Rr ** 2
    G = (sp.diff(psi, y) * sp.diff(F, x) - sp.diff(psi, x) * sp.diff(F, y)) / Rr
    at = {x: 0, y: 0}
    print('witness G =', sp.nsimplify(G.subs(at)), ' dF^dG(R,z) =',
          sp.nsimplify((sp.diff(F, x) * sp.diff(G, y) - sp.diff(F, y) * sp.diff(G, x)).subs(at)), flush=True)
