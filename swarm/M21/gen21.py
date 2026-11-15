"""M21: exact (mod p) generators for low jets of the vacuum witness system and generation-transfer ranks.

random_jet(S, Lmax, rng, level1=None, fixed=None): a random point of Z_Lmax built level by level (each level is an
affine solve in the level's unknowns); returns None if a level is inconsistent (needs Phi = 0: only Lmax <= 3 is
unobstructed).
gen_kernel_dims(n, X3, gens): for a 3-jet X3 (levels <= 3), the dimension of the subspace of the level-n symbol
kernel that survives `gens` generations (levels n+1 .. n+gens solvable to first order in the level-n variation,
all intermediate kernels free).  gens = 1: junk (5 if S(0) != 0 on U); gens = 2: junk surviving the second
generation transfer.
"""
import numpy as np
from lib21 import *


def lift(S_small, X_small, S_big):
    """embed a stage-L vector into a higher stage layout (same level ordering)"""
    X = np.zeros(S_big.nunk, dtype=X_small.dtype)
    X[:S_small.nunk] = X_small
    return X


def random_jet(S, Lmax, rng, level1=None, kernel_coeffs=None):
    p = S.p
    X = np.zeros(S.nunk, dtype=np.int64)
    lev, rlev = S.collev, S.rowlev
    # level 1: B0, u0 with u0.B0 = 1
    c1 = np.nonzero(lev == 1)[0]
    if level1 is None:
        while True:
            B0 = rng.integers(1, p, 3); u0 = rng.integers(1, p, 3)
            d = int(B0 @ u0 % p)
            if d:
                break
        u0 = u0 * inv(d, p) % p
    else:
        B0, u0 = [np.array(v, dtype=np.int64) % p for v in level1]
    # chi_1 free coefficients are x, y, z (z-exponent <= 1) in the order of the harmonic basis
    H, hdeg, free = S.R.harmonic_basis()
    for i in c1:
        c = S.cols[i]
        if c[0] == 'chi':
            m = free[c[2]]
            X[i] = B0[[k for k in range(3) if m[k] == 1][0]]
        else:
            X[i] = u0[c[2]]
    assert not np.any(S.residual(X)[rlev == 1] % p)
    for L in range(2, Lmax + 1):
        cols = np.nonzero(lev == L)[0]
        rows = np.nonzero(rlev <= L)[0]
        F0 = S.residual(X)[rows] % p
        J = S.jacobian(X)[np.ix_(rows, cols)]
        x, N = solve_affine(J, (-F0) % p, p)
        if x is None:
            return None
        k = rng.integers(0, p, N.shape[1]) if kernel_coeffs is None else kernel_coeffs(L, N.shape[1])
        X[cols] = (x + N @ k) % p
        assert not np.any(S.residual(X)[rows] % p)
    return X


def gen_kernel_dims(S, X3, n, gens):
    """S: Stage(n+gens, p); X3: jet with levels <= 3 filled (others zero)."""
    p = S.p
    lev, rlev = S.collev, S.rowlev
    J = S.jacobian(X3)
    cols = np.nonzero((lev >= n) & (lev <= n + gens))[0]
    rows = np.nonzero((rlev >= n) & (rlev <= n + gens))[0]
    M = J[np.ix_(rows, cols)]
    N = nullspace(M, p)
    top = N[(lev[cols] == n)]
    return rank(top, p), N.shape[1]


def base_data(S, X):
    """B0, u0, H, U (grad u at 0: U[i][j] = d_j u_i), G0, W0 etc. mod p"""
    R, p = S.R, S.p
    chi, u = S.fields(X)
    B = grad(R, chi)
    F = dot(R, B, B)
    gF = grad(R, F)
    G = dot(R, B, gF)
    gG = grad(R, G)
    B0 = np.array([b[0] for b in B]); u0 = np.array([c[0] for c in u])
    gF0 = np.array([c[0] for c in gF]); gG0 = np.array([c[0] for c in gG])
    cr = np.array([(gF0[1] * gG0[2] - gF0[2] * gG0[1]) % p, (gF0[2] * gG0[0] - gF0[0] * gG0[2]) % p,
                   (gF0[0] * gG0[1] - gF0[1] * gG0[0]) % p])
    W0 = int(cr @ B0 % p)
    Sm, Am = strain(R, u)
    S0 = np.array([[Sm[i][j][0] for j in range(3)] for i in range(3)])
    return dict(B0=B0, u0=u0, G0=int(G[0]), W0=W0, S0=S0, cross=cr)
