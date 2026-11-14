"""Background direction fields for zj.py (M8): Taylor series at the base point 0 in local coordinates.

axi(n, X0, Z0, Psi, F): Btil = rho B = grad Psi x xi + F xi, xi = (-Y, X, 0), rho = X^2 + Y^2, at the global point
  (X0, 0, Z0); Psi, F given as 2-variable coefficient arrays in (u1, u2) = (rho - X0^2, Z - Z0), or F as an S3.
  Btil = (-Psi_Z X - F Y, -Psi_Z Y + F X, 2 rho Psi_rho).
solovev(n, name): P1's seeds A, C, D (Psi = c1 R^4/8 + c2 Z^2/2 + c3 R^2 + c4 (R^4 - 4 R^2 Z^2),
  F^2 = f0^2 - 2 c2 (Psi - Psi0)), base point (R0, 0, Z0).
random_field(n, rng, deg): random polynomial vector field with B(0) = (b0, b1, 1)-generic.
"""
import numpy as np
from zj import S3, P, q, inv_mod

SEEDS = {
    # c1, c2, c3, c4, f0, R0, Z0   (P1 rigid_rank.py)
    'A': ('13/10', '7/10', '-9/20', '11/100', '19/10', '21/20', '3/10'),
    'B': ('2', '0', '-1/2', '0', '2', '19/20', '1/4'),
    'C': ('-3/5', '11/10', '4/5', '-7/50', '7/5', '6/5', '-2/5'),
    'D': ('1', '1/3', '-2/7', '3/40', '5/3', '9/10', '1/2'),
}


def poly2(coef, U1, U2, n):
    """sum coef[i,j] U1^i U2^j as S3."""
    out = S3.const(0, n)
    p1 = [S3.const(1, n)]
    for _ in range(coef.shape[0]):
        p1.append(p1[-1] * U1)
    p2 = [S3.const(1, n)]
    for _ in range(coef.shape[1]):
        p2.append(p2[-1] * U2)
    for i in range(coef.shape[0]):
        for j in range(coef.shape[1]):
            if coef[i, j] % P:
                out = out + p1[i] * p2[j] * int(coef[i, j])
    return out


def dcoef(coef, ax):
    c = np.zeros_like(coef)
    if ax == 0:
        k = np.arange(1, coef.shape[0])
        c[:-1, :] = coef[1:, :] * k[:, None] % P
    else:
        k = np.arange(1, coef.shape[1])
        c[:, :-1] = coef[:, 1:] * k[None, :] % P
    return c


def local_vars(n, X0, Z0):
    x, y, z = (S3.var(a, n) for a in range(3))
    X = x + q(X0)
    Y = y
    U1 = x * x + y * y + x * (2 * q(X0) % P)       # rho - X0^2
    U2 = z
    return X, Y, U1, U2


def axi(n, X0, Z0, Psi, F):
    X, Y, U1, U2 = local_vars(n, X0, Z0)
    rho = U1 + q(X0) * q(X0) % P
    Psr = poly2(dcoef(Psi, 0), U1, U2, n)
    PsZ = poly2(dcoef(Psi, 1), U1, U2, n)
    Fs = F if isinstance(F, S3) else poly2(F, U1, U2, n)
    return [-(PsZ * X) - Fs * Y, -(PsZ * Y) + Fs * X, rho * Psr * 2]


def solovev(n, name):
    c1, c2, c3, c4, f0, R0, Z0 = SEEDS[name]
    c1, c2, c3, c4, f0r = (q(v) for v in (c1, c2, c3, c4, f0))
    s0 = q(R0) * q(R0) % P
    z0 = q(Z0)
    # Psi as polynomial in (u1, u2) = (rho - s0, Z - z0): expand c1 rho^2/8 + c2 Z^2/2 + c3 rho + c4 (rho^2 - 4 rho Z^2)
    Psi = np.zeros((4, 4), dtype=np.int64)

    def addterm(coef, a, b):
        # coef * rho^a Z^b with rho = u1 + s0, Z = u2 + z0
        from math import comb
        for i in range(a + 1):
            for j in range(b + 1):
                Psi[i, j] = (Psi[i, j] + coef * comb(a, i) * pow(s0, a - i, P) % P * comb(b, j) % P
                             * pow(z0, b - j, P)) % P
    addterm(c1 * inv_mod(8) % P, 2, 0)
    addterm(c2 * inv_mod(2) % P, 0, 2)
    addterm(c3, 1, 0)
    addterm(c4, 2, 0)
    addterm((-4 * c4) % P, 1, 2)
    X, Y, U1, U2 = local_vars(n, R0, Z0)
    Psi0 = int(Psi[0, 0])
    Pser = poly2(Psi, U1, U2, n)
    if c2 == 0:
        Fs = S3.const(f0r, n)
    else:
        Fs = (S3.const(f0r * f0r % P, n) - (Pser - Psi0) * (2 * c2 % P)).sqrt(f0r)
    return axi(n, R0, Z0, Psi, Fs)


def random_axi(n, rng, X0='21/20', Z0='3/10', deg=None, F_from_Psi=False):
    """random Psi(u1,u2), F(u1,u2) (no force balance)."""
    deg = deg or n + 1
    Psi = rng.integers(0, P, size=(deg + 1, deg + 1)).astype(np.int64)
    Psi[0, 0] = 0
    F = rng.integers(0, P, size=(deg + 1, deg + 1)).astype(np.int64)
    return axi(n, X0, Z0, Psi, F), (Psi, F)


def random_field(n, rng, deg=None):
    deg = n if deg is None else deg
    out = []
    i = np.arange(n + 1)
    dg = i[:, None, None] + i[None, :, None] + i[None, None, :]
    for c in range(3):
        a = rng.integers(0, P, size=(n + 1,) * 3).astype(np.int64)
        a[dg > deg] = 0
        out.append(S3(a % P, n))
    return out
