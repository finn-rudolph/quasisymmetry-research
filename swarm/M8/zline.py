"""det O_2 along lines B(lam) = B0 + lam*B1 in the space of direction-field jets (M8), exact mod P.

F(lam) = gcd of two random compressions det(R A_8(lam) C)  (= content of the maximal minors of A_8 on the line),
G(lam) = same for A_8'' (columns with zero strain at 0).  The strain survives (rank O_2 < 2) exactly at roots of F
that are not accidents; Q = F/G is the candidate O_2-factor.  Roots of Q in F_P are checked directly.

usage: zline.py k [seed] [base]   k = degree of the homogeneous part varied (B1 homogeneous of degree k)
       base in {rand, raxi, A}: background B0.
"""
import sys
import time
import numpy as np
from sympy.polys.galoistools import gf_gcd, gf_quo, gf_rem, gf_pow_mod, gf_factor_sqf, gf_degree, gf_monic, gf_sqf_list
from sympy.polys.domains import ZZ
from zj import build, Layout, rank, rref, split_strain, kernel, P, S3, inv_mod
from seeds import random_field, random_axi, solovev

L = 8


def det_mod(M):
    M = M.copy() % P
    n = M.shape[0]
    det = 1
    for c in range(n):
        nz = np.nonzero(M[c:, c])[0]
        if len(nz) == 0:
            return 0
        k = c + nz[0]
        if k != c:
            M[[c, k]] = M[[k, c]]
            det = -det
        piv = int(M[c, c])
        det = det * piv % P
        inv = inv_mod(piv)
        rows = np.arange(c + 1, n)
        f = M[rows, c] * inv % P
        M[c + 1:, c:] = (M[c + 1:, c:] - f[:, None] * M[c, c:][None, :]) % P
    return det % P


def interp(xs, ys):
    """Newton interpolation mod P; returns coefficient list (highest first) as python ints."""
    n = len(xs)
    coef = list(ys)
    for j in range(1, n):
        for i in range(n - 1, j - 1, -1):
            coef[i] = (coef[i] - coef[i - 1]) * inv_mod(xs[i] - xs[i - j]) % P
    # expand Newton form to monomial (highest degree first)
    poly = [coef[-1]]
    for i in range(n - 2, -1, -1):
        # poly = poly*(x - xs[i]) + coef[i]
        new = poly + [0]
        for t in range(len(poly)):
            new[t + 1] = (new[t + 1] - xs[i] * poly[t]) % P
        new[-1] = (new[-1] + coef[i]) % P
        poly = new
    while len(poly) > 1 and poly[0] == 0:
        poly = poly[1:]
    return poly


def roots_Fp(f):
    """roots in F_P of polynomial f (list, highest first)."""
    f = gf_monic(f, P, ZZ)[1]
    if gf_degree(f) <= 0:
        return []
    xp = gf_pow_mod([1, 0], P, f, P, ZZ)
    g = gf_gcd(f, _sub(xp, [1, 0]), P, ZZ)
    out = []
    for fac, _ in gf_factor_sqf(g, P, ZZ)[1]:
        if gf_degree(fac) == 1:
            out.append((-fac[1] * inv_mod(fac[0])) % P)
    return sorted(out)


def _sub(a, b):
    n = max(len(a), len(b))
    a = [0] * (n - len(a)) + list(a)
    b = [0] * (n - len(b)) + list(b)
    r = [(x - y) % P for x, y in zip(a, b)]
    while len(r) > 1 and r[0] == 0:
        r = r[1:]
    return r


def homog_field(n, rng, k):
    i = np.arange(n + 1)
    dg = i[:, None, None] + i[None, :, None] + i[None, None, :]
    out = []
    for c in range(3):
        a = rng.integers(0, P, size=(n + 1,) * 3).astype(np.int64)
        a[dg != k] = 0
        out.append(S3(a, n))
    return out


def setup(k, seed=0, base='rand'):
    rng = np.random.default_rng(seed)
    n = L
    if base == 'rand':
        B0 = random_field(n, rng)
    elif base == 'raxi':
        B0, _ = random_axi(n, rng)
    else:
        B0 = solovev(n, base)
    B1 = homog_field(n, rng, k)
    return B0, B1, rng


def mats(B0, B1, lam, lay):
    B = [b0 + b1 * lam for b0, b1 in zip(B0, B1)]
    M, _ = build(B, L, lay)
    b0 = [int(b.a[0, 0, 0]) for b in B]
    A2, As, Sb = split_strain(M, lay, b0)
    return M, A2, As, Sb


def affine(B0, B1, lay):
    """M(lam) = M0 + lam*M1 (exact: A is affine in B); same for A2 (B1(0) = 0 keeps the strain basis fixed)."""
    M0, _ = build(B0, L, lay)
    Z = [S3.const(0, L) for _ in range(3)]
    MD, _ = build(Z, L, lay)
    MB1, _ = build(B1, L, lay)
    M1 = (MB1 - MD) % P
    b0 = [int(b.a[0, 0, 0]) for b in B0]
    assert all(int(b.a[0, 0, 0]) == 0 for b in B1)
    A20, As0, _ = split_strain(M0, lay, b0)
    A21, As1, _ = split_strain(M1, lay, b0)
    return (M0, M1), (A20, A21)


def compress(Rm, X, Cm):
    Y = (Rm @ (X % P)) % P
    return (Y @ Cm) % P


def det_poly(pair, rng, ncompr=2):
    """gcd over random compressions of det(R (X0 + lam X1) C), R, C of the generic rank of X."""
    X0, X1 = pair
    r = rank(X0)
    r1 = rank(X1)
    npts = min(r, r1) + 3
    xs = list(range(1, npts + 1))
    polys = []
    for _ in range(ncompr):
        R = rng.integers(0, P, size=(r, X0.shape[0])).astype(np.int64)
        C = rng.integers(0, P, size=(X0.shape[1], r)).astype(np.int64)
        Y0, Y1 = compress(R, X0, C), compress(R, X1, C)
        ys = [det_mod((Y0 + x * Y1) % P) for x in xs]
        f = interp(xs, ys)
        assert len(f) - 1 <= min(r, r1), 'degree exceeds bound'
        polys.append(f)
    g = polys[0]
    for f in polys[1:]:
        g = gf_gcd(g, f, P, ZZ)
    return r, r1, [len(f) - 1 for f in polys], g


if __name__ == '__main__':
    k = int(sys.argv[1])
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    base = sys.argv[3] if len(sys.argv) > 3 else 'rand'
    lay = Layout(L)
    B0, B1, rng = setup(k, seed, base)
    t0 = time.time()
    pM, pA2 = affine(B0, B1, lay)
    rA, r1, dA, F = det_poly(pM, rng)
    rA2, r12, dA2, G = det_poly(pA2, rng)
    print(f'k={k} seed={seed} base={base}: rank A={rA} (rank A1={r1}), rank A2={rA2}; deg compr(A) {dA}, '
          f'deg F=gcd {len(F)-1}; deg compr(A2) {dA2}, deg G {len(G)-1}  ({time.time()-t0:.0f}s)')
    Q, rem = gf_quo(F, G, P, ZZ), gf_rem(F, G, P, ZZ)
    print('  G divides F:', rem == [] or rem == [0], ' deg Q = F/G:', len(Q) - 1,
          ' sqf structure of F:', [(gf_degree(a), m) for a, m in gf_sqf_list(F, P, ZZ)[1]],
          ' of G:', [(gf_degree(a), m) for a, m in gf_sqf_list(G, P, ZZ)[1]])
    rts = roots_Fp(F)
    print('  roots of F in F_p:', rts)
    for lam in rts:
        M = (pM[0] + lam * pM[1]) % P
        A2 = (pA2[0] + lam * pA2[1]) % P
        rM, rA2_ = rank(M), rank(A2)
        print(f'    lam={lam}: rank A={rM}, rank A2={rA2_}, rank O_2={rM - rA2_}', flush=True)
