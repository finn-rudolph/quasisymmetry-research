"""Points of Z_2 = {direction-field jets whose V(B) level-8 system has a solution with non-zero strain at 0} (M8).

Witness parametrisation: zeta (degree <= 8) with div zeta = 0 and det S_zeta = 0 to degree 7, S_zeta(0) = S0 =
[[c, s, 0], [s, -c, 0], [0, 0, 0]] (rank 2), solved degree by degree (both conditions are linear in the top part
zeta_{d+1}: div, and tr(adj S0 S_d) = -(S_d)_zz); then B = (a, b, 1) = ker S_zeta to degree 7.  At B the matrix
A_8(B) has zeta in its kernel.  Tangent space of {rank A_8 <= 471} at B: delta B with w^T A(delta B) zeta = 0 for all
w in the left kernel of A_8(B)  (columns of the structural kernel give automatic zeros).

usage: zpoint.py seed [L]
"""
import sys
import itertools
import numpy as np
from zj import (build, Layout, rank, kernel, left_kernel, strain_rows, split_strain, P, S3, inv_mod, monos)

L = int(sys.argv[2]) if len(sys.argv) > 2 else 8
n = L


def hom_monos(d):
    return [m for m in itertools.product(range(d + 1), repeat=3) if sum(m) == d]


def series_from_poly(coefs):
    """dict mono -> value  ->  S3"""
    a = np.zeros((n + 1,) * 3, dtype=np.int64)
    for m, v in coefs.items():
        a[m] = v % P
    return S3(a, n)


def strain_series(Z):
    """S_ij = (d_i Z_j + d_j Z_i)/2 as S3 (with the factor 1/2)."""
    h = inv_mod(2)
    return [[(Z[j].d(i) + Z[i].d(j)) * h for j in range(3)] for i in range(3)]


def det3(S):
    return (S[0][0] * (S[1][1] * S[2][2] - S[1][2] * S[2][1]) - S[0][1] * (S[1][0] * S[2][2] - S[1][2] * S[2][0])
            + S[0][2] * (S[1][0] * S[2][1] - S[1][1] * S[2][0]))


def coef(s, m):
    return int(s.a[m]) % P


def solve_mod(A, b, rng):
    """random solution of A x = b mod P (A: m x k), or None."""
    from zj import rref
    m, k = A.shape
    Ab = np.hstack([A % P, (b % P)[:, None]])
    r, piv, R = rref(Ab.copy())
    if k in piv:
        return None
    x = rng.integers(0, P, size=k).astype(np.int64)
    free = [c for c in range(k) if c not in piv]
    x_free = x.copy()
    x = np.zeros(k, dtype=np.int64)
    for c in free:
        x[c] = x_free[c]
    for i, pc in enumerate(piv):
        x[pc] = (R[i, k] - int(np.dot(R[i, free] % P, x[free] % P) % P)) % P
    return x % P


def witness(rng, c=1, s=0):
    """zeta as 3 S3 series (degree <= 8)."""
    Z = [S3.const(0, n) for _ in range(3)]
    # degree 1: grad zeta = S0 + Omega
    om = rng.integers(0, P, size=3)
    G = np.array([[c, s - om[0], -om[1]], [s + om[0], -c, -om[2]], [om[1], om[2], 0]]) % P
    G[0, 1] = (s + om[0]) % P
    G[1, 0] = (s - om[0]) % P
    G[0, 2] = om[1] % P
    G[2, 0] = (-om[1]) % P
    G[1, 2] = om[2] % P
    G[2, 1] = (-om[2]) % P
    for i in range(3):
        for j in range(3):
            e = [0, 0, 0]
            e[j] = 1
            Z[i].a[tuple(e)] = G[i, j]
    # translations: random
    for i in range(3):
        Z[i].a[0, 0, 0] = int(rng.integers(0, P))
    for d in range(1, L):          # conditions at degree d fix zeta_{d+1}
        tops = hom_monos(d + 1)
        rows = hom_monos(d)
        # current residuals at degree d (with zeta_{d+1} = 0)
        S = strain_series(Z)
        divz = Z[0].d(0) + Z[1].d(1) + Z[2].d(2)
        det = det3(S)
        # linear map zeta_{d+1} -> (div at degree d, (S0 adjugate pairing) at degree d)
        ncol = 3 * len(tops)
        A = np.zeros((2 * len(rows), ncol), dtype=np.int64)
        rhs = np.zeros(2 * len(rows), dtype=np.int64)
        ridx = {m: i for i, m in enumerate(rows)}
        # d det(S0)[dS] = tr(adj(S0) dS); adj(S0) = diag(0,0,-(c^2+s^2)) for S0 = [[c,s,0],[s,-c,0],[0,0,0]]
        kz = (-(c * c + s * s)) % P
        for ci in range(3):
            for ti, m in enumerate(tops):
                col = ci * len(tops) + ti
                for ax in range(3):
                    if m[ax] == 0:
                        continue
                    mm = list(m)
                    mm[ax] -= 1
                    r = ridx[tuple(mm)]
                    if ax == ci:       # div
                        A[r, col] = (A[r, col] + m[ax]) % P
                    if ax == 2 and ci == 2:   # (S_d)_zz = d_z zeta_z
                        A[len(rows) + r, col] = (A[len(rows) + r, col] + kz * m[ax]) % P
        for m, r in ridx.items():
            rhs[r] = (-coef(divz, m)) % P
            rhs[len(rows) + r] = (-coef(det, m)) % P
        x = solve_mod(A, rhs, rng)
        assert x is not None, f'no solution at degree {d}'
        for ci in range(3):
            for ti, m in enumerate(tops):
                Z[ci].a[m] = x[ci * len(tops) + ti]
    S = strain_series(Z)
    divz = Z[0].d(0) + Z[1].d(1) + Z[2].d(2)
    det = det3(S)
    deg = np.add.outer(np.add.outer(np.arange(n + 1), np.arange(n + 1)), np.arange(n + 1))
    assert not np.any(divz.a[deg <= L - 1]) and not np.any(det.a[deg <= L - 1]), 'witness failed'
    return Z, S


def kernel_field(S, c=1, s=0):
    """B = (a, b, 1) with S B = 0 to degree L-1 (S0 = [[c,s,0],[s,-c,0],[0,0,0]])."""
    a = S3.const(0, n)
    b = S3.const(0, n)
    one = S3.const(1, n)
    deg = np.add.outer(np.add.outer(np.arange(n + 1), np.arange(n + 1)), np.arange(n + 1))
    det2 = (-(c * c) - s * s) % P
    idet = inv_mod(det2)
    for d in range(1, L):
        # residual r = S (a, b, 1) at degree d with a_d = b_d = 0; S0 (a_d, b_d) = -r_xy
        r = [S[i][0] * a + S[i][1] * b + S[i][2] for i in range(3)]
        for m in hom_monos(d):
            rx, ry = coef(r[0], m), coef(r[1], m)
            # solve [[c, s],[s, -c]] (ad, bd) = (-rx, -ry)
            ad = ((-c) * (-rx) - s * (-ry)) % P * idet % P
            bd = ((-s) * (-rx) + c * (-ry)) % P * idet % P
            a.a[m] = ad
            b.a[m] = bd
    r = [S[i][0] * a + S[i][1] * b + S[i][2] for i in range(3)]
    for i in range(3):
        assert not np.any(r[i].a[deg <= L - 1]), f'S B != 0 in component {i}'
    return [a, b, one]


def zeta_vector(Z, lay):
    v = np.zeros(lay.ncol, dtype=np.int64)
    for c in range(3):
        for m in lay.cm:
            v[lay.col(c, m)] = int(Z[c].a[m]) % P
    return v


def ES_map(Z, lay):
    """matrix (nrow x 3*nmono(L-1)) of delta B -> A_E(delta B) zeta, delta B coefficients of degree <= L-1."""
    S = strain_series(Z)
    bm = monos(L - 1)
    out = np.zeros((lay.nrow, 3 * len(bm)), dtype=np.int64)
    for j in range(3):
        for k, m in enumerate(bm):
            # delta B = x^m e_j: E_i = 2 S_ij x^m
            for i in range(3):
                Sij = S[i][j].a
                for rm, ridx in zip(lay.rm, range(len(lay.rm))):
                    if all(rm[t] >= m[t] for t in range(3)):
                        src = tuple(rm[t] - m[t] for t in range(3))
                        val = 2 * int(Sij[src]) % P
                        if val:
                            out[i * lay.nr1 + ridx, j * len(bm) + k] = val
    return out


if __name__ == '__main__':
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    rng = np.random.default_rng(seed)
    c, s = 1, int(rng.integers(0, 50))
    Z, S = witness(rng, c, s)
    B = kernel_field(S, c, s)
    lay = Layout(L)
    M, _ = build(B, L, lay)
    z = zeta_vector(Z, lay)
    print('A_8(B) zeta == 0:', not np.any((M @ z) % P))
    rM = rank(M)
    A2, As, _ = split_strain(M, lay, [0, 0, 1])
    rA2 = rank(A2)
    print(f'rank A_8 = {rM} (generic 472), rank A_8\'\' = {rA2}, rank O_2 = {rM - rA2}')
    Wl = left_kernel(M)                     # (nleft x nrow)
    print('left kernel dim', Wl.shape[0])
    T = (Wl % P) @ (ES_map(Z, lay) % P) % P
    rT = rank(T)
    print(f'L={L}: tangent conditions w^T A(dB) zeta: rank {rT} of {T.shape}  -> codim of Z_A at this point = {rT}')
    bm = monos(L - 1)
    degs = np.array([sum(m) for m in bm] * 3)
    print('  rank of T on dB of degree >= k, k=0..L-1:', [rank(T[:, degs >= k].copy()) for k in range(L)])
    print('  rank of T on dB of degree == k, k=0..L-1:', [rank(T[:, degs == k].copy()) for k in range(L)])
    # also: directions dB = f B (f any function) must be tangent (B -> fB invariance)
    bm = monos(L - 1)
    fl = []
    for k, m in enumerate(bm[:10]):
        vec = np.zeros(3 * len(bm), dtype=np.int64)
        f = S3.const(0, n)
        f.a[m] = 1
        for j in range(3):
            fb = f * B[j]
            for kk, mm in enumerate(bm):
                vec[j * len(bm) + kk] = int(fb.a[mm]) % P
        fl.append(vec)
    print('f*B directions tangent:', not np.any((T @ np.array(fl).T) % P))
