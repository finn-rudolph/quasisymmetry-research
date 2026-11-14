"""Check the closed-form accident criterion against M8's exact V(B) jet matrix A_8 (= P1's M_6), mod p (M11).
B = (Bx, By, 1) polynomial of degree 7, normalised: Bx = p1x x + p1y y + al z + ..., By = q1x x + q1y y + ... (no z),
mu = 2 Q2_zz + al (p1y + q1x)  (Q2_zz = coefficient of z^2 in By),  shear sigma = (p1x - q1y, p1y + q1x).
Cases: generic / mu = 0 / sigma = 0 / both.  Prints rank A_8, rank A_8'' (zero strain at 0) and the degrees of the
kernel (projection dims onto K-jets).
usage: mucheck.py seed
"""
import sys
import numpy as np
sys.path.insert(0, 'swarm/M8')
from zj import build, Layout, rank, split_strain, proj_dims, P, inv_mod

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
rng = np.random.default_rng(1000 + seed)
L, n = 8, 7
lay = Layout(L)


def field(case):
    Bx = rng.integers(0, P, size=(n + 1,) * 3).astype(np.int64)
    By = rng.integers(0, P, size=(n + 1,) * 3).astype(np.int64)
    i = np.arange(n + 1)
    deg = i[:, None, None] + i[None, :, None] + i[None, None, :]
    for Bc in (Bx, By):
        Bc[deg > n] = 0
        Bc[deg == 0] = 0
    Bz = np.zeros_like(Bx)
    Bz[0, 0, 0] = 1
    By[0, 0, 1] = 0                         # curvature along x
    al, p1x, p1y = int(Bx[0, 0, 1]), int(Bx[1, 0, 0]), int(Bx[0, 1, 0])
    q1x, q1y = int(By[1, 0, 0]), int(By[0, 1, 0])
    if 'sigma' in case:
        q1y = p1x
        q1x = (-p1y) % P
        By[1, 0, 0], By[0, 1, 0] = q1x, q1y
    if 'mu' in case:
        By[0, 0, 2] = (-al * ((p1y + q1x) % P) % P) * inv_mod(2) % P
    mu = (2 * int(By[0, 0, 2]) + al * (p1y + q1x)) % P
    sig = ((p1x - q1y) % P, (p1y + q1x) % P)
    return [Bx, By, Bz], mu, sig


for case in ('generic', 'mu', 'sigma', 'mu+sigma'):
    B, mu, sig = field(case)
    M, _ = build(B, L, lay)
    A2, As, _ = split_strain(M, lay, [0, 0, 1])
    pd, dk = proj_dims(M, lay)
    print('%-9s mu=%9d sigma=%s: rank A_8 %d, rank A_8\'\' %d, dim ker %d, kernel proj by degree %s'
          % (case, mu, sig, rank(M), rank(A2), dk, pd), flush=True)
