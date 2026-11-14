"""Cartesian zeta-form of the class-(c) kernel (M12): at a class-(c) solution with field B, the extended kernel of
P1's operator is V_ext(B)/Killing, where
    V_ext(B) = { zeta : div zeta = 0,  sigma(B) = 0,  L_B sigma = 0 },   sigma_k = sum_j (d_k zeta_j + d_j zeta_k) B_j
(general form: C and D per line).  Boozer form adds sigma ^ dpsi = 0 (not implemented here).
The system makes sense for ANY vector field B (no solution property needed); coefficients are polynomial in B's jet.
Level L: columns = Taylor coefficients of zeta (degree <= L); rows: div zeta and sigma(B) to degree L-1,
(L_B sigma)_k (k = 0,1,2) to degree L-2.
"""
import numpy as np
from m12lib import S3, P, inv_mod, monos3, frac, rank, kernel


def solovev_B(n, name='A'):
    """Actual field B = grad Psi x grad phi + F grad phi of P1's Solov'ev seed, Taylor series at (R0, 0, Z0)."""
    import sys
    sys.path.insert(0, 'swarm/P1')
    from rigid_rank import SEEDS
    c1, c2, c3, c4, f0, R0, Z0 = (frac(v) for v in SEEDS[name])
    one = S3.const(1, n)
    x = S3.zero(n); x.a[1, 0, 0] = 1
    y = S3.zero(n); y.a[0, 1, 0] = 1
    z = S3.zero(n); z.a[0, 0, 1] = 1
    X = x + R0; Z = z + Z0
    rho = X * X + y * y
    i8, i2 = inv_mod(8), inv_mod(2)
    Psi = rho * rho * (c1 * i8 % P) + Z * Z * (c2 * i2 % P) + rho * c3 + (rho * rho - rho * Z * Z * 4) * c4
    Psi_r = rho * (c1 * inv_mod(4) % P) + one * c3 + (rho * 2 - Z * Z * 4) * c4
    Psi_Z = Z * c2 - rho * Z * (8 * c4 % P)
    Psi0 = int(Psi.a[0, 0, 0])
    F2 = one * (f0 * f0 % P) - (Psi - Psi0) * (2 * c2 % P)
    # sqrt by Newton, F(0) = f0
    F = one * f0
    for _ in range(8):
        F = (F + F2 * inv(F)) * i2
    irho = inv(rho)
    B = [(-(X * Psi_Z) - y * F) * irho, (-(y * Psi_Z) + X * F) * irho, Psi_r * 2]
    u = [-(y * 1), X * 1, S3.zero(n)]                 # Killing rotation about the Z axis
    return B, Psi, u


def inv(a):
    n = a.n
    b = S3.const(inv_mod(int(a.a[0, 0, 0])), n)
    one = S3.const(1, n)
    for _ in range(6):
        b = b + b * (one - a * b)
    return b


def random_B(n, rng):
    B = []
    for c in range(3):
        s = S3.zero(n)
        s.a = rng.integers(0, P, size=(n + 1,) * 3).astype(np.int64)
        s.a[~S3.mask(n)] = 0
        B.append(s)
    return B


def terms(B):
    """list of (eq, comp, alpha, coefficient series); eqs: 0 div, 1 sigma(B), 2,3,4 (L_B sigma)_k."""
    T = []
    e = lambda *ix: tuple(sum(1 for q in ix if q == a) for a in range(3))
    n = B[0].n
    one = S3.const(1, n)
    for c in range(3):
        T.append((0, c, e(c), one))
    for i in range(3):
        for j in range(3):
            T.append((1, j, e(i), B[i] * B[j] * 2))
    dB = [[B[j].d(k) for k in range(3)] for j in range(3)]           # dB[j][k] = d_k B_j
    BgB = [sum((B[i] * dB[j][i] for i in range(3)), S3.zero(n)) for j in range(3)]   # (B.grad) B_j
    for k in range(3):
        eq = 2 + k
        for i in range(3):
            for j in range(3):
                bb = B[i] * B[j]
                T.append((eq, j, e(i, k), bb))          # B_i B_j d_i d_k zeta_j
                T.append((eq, k, e(i, j), bb))          # B_i B_j d_i d_j zeta_k
        for j in range(3):
            T.append((eq, j, e(k), BgB[j]))             # (B.grad B_j) d_k zeta_j
            T.append((eq, k, e(j), BgB[j]))             # (B.grad B_j) d_j zeta_k
            for l in range(3):
                c = dB[j][k] * B[l]
                T.append((eq, l, e(j), c))              # (d_k B_j) B_l d_j zeta_l
                T.append((eq, j, e(l), c))              # (d_k B_j) B_l d_l zeta_j
    return T


def build(B, L, dmax=None):
    T = terms(B)
    if dmax is None:
        dmax = {0: L - 1, 1: L - 1, 2: L - 2, 3: L - 2, 4: L - 2}
    rowmap, rowmeta, nrow = {}, [], 0
    for eq in range(5):
        rm = -np.ones((L + 2,) * 3, dtype=np.int64)
        for mo in monos3(dmax[eq]):
            rm[mo] = nrow; nrow += 1; rowmeta.append((eq, mo))
        rowmap[eq] = rm
    meta = [(c, mo) for c in range(3) for mo in monos3(L)]
    cidx = {mt: i for i, mt in enumerate(meta)}
    M = np.zeros((nrow, len(meta)), dtype=np.int64)
    ff = lambda a, k: int(np.prod([a - r for r in range(k)])) if k else 1
    for (eq, c, al, ser) in T:
        rm = rowmap[eq]
        for mo in monos3(L):
            if mo[0] < al[0] or mo[1] < al[1] or mo[2] < al[2]:
                continue
            s0 = (mo[0] - al[0], mo[1] - al[1], mo[2] - al[2])
            A = dmax[eq] - sum(s0)
            if A < 0:
                continue
            fac = ff(mo[0], al[0]) * ff(mo[1], al[1]) * ff(mo[2], al[2]) % P
            blk = ser.a[:A + 1, :A + 1, :A + 1]
            rows = rm[s0[0]:s0[0] + A + 1, s0[1]:s0[1] + A + 1, s0[2]:s0[2] + A + 1]
            ok = (rows >= 0) & (blk != 0)
            if ok.any():
                ci = cidx[(c, mo)]
                M[rows[ok], ci] = (M[rows[ok], ci] + fac * blk[ok]) % P
    return M, meta, rowmeta


def proj_dims(M, meta, L):
    deg = np.array([sum(m[1]) for m in meta])
    nc = M.shape[1]; r = rank(M)
    return [(nc - r) - (int((deg > K).sum()) - rank(M[:, deg > K])) for K in range(L + 1)], nc - r


if __name__ == '__main__':
    import sys
    L = int(sys.argv[1])
    B, Psi, u = solovev_B(L + 3, 'A')
    M, meta, rowmeta = build(B, L)
    pr, kd = proj_dims(M, meta, L)
    print(f'seed A, L={L}: matrix {M.shape}, kernel {kd}; projection dims K=0..L {pr}  (expected low: K+6, K>=1)')
    # check: alpha(Psi) u in the kernel for a few alpha
    rng = np.random.default_rng(1)
    Br = random_B(L + 3, rng)
    Mr, _, _ = build(Br, L)
    pr2, kd2 = proj_dims(Mr, meta, L)
    print(f'random B, L={L}: kernel {kd2}; projection dims {pr2}')
