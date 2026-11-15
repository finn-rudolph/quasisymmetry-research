"""E3: is the fibre of Z_9 over a fixed 2-jet (2-dimensional in the level-3 coordinates) an affine plane?
From X3's centre: move by eps along a frozen-2-jet tangent direction, re-solve stage 9 (Gauss-Newton, min-norm
correction with the 2-jet and two level-3 chart coordinates held fixed), measure the level-3 deviation from the
tangent plane.  float64."""
import numpy as np
from lib21 import *

X = load_x3_center()
S9 = Stage(9)
lev = S9.collev
J = S9.jacobian(X)
U_, sv, Vt = np.linalg.svd(J)
N = Vt[561:].T
A = N[lev <= 2]
_, s2, v2t = np.linalg.svd(A)
N2 = N @ v2t[12:].T                       # frozen 2-jet tangent (21)
A3 = N2[lev == 3]
u3, s3, v3t = np.linalg.svd(A3, full_matrices=False)
D = N2 @ v3t[:2].T                        # two tangent vectors moving level 3 (594 x 2)
D3 = D[lev == 3]                          # their level-3 parts (25 x 2)
Q3, _ = np.linalg.qr(D3)                  # orthonormal basis of the tangent plane in level-3 coordinates
i3 = np.nonzero(lev == 3)[0]
low = np.nonzero(lev <= 2)[0]


def project(Y, target_c):
    """Newton: solve F(Y) = 0 with levels <= 2 fixed and the plane coordinates Q3^T (Y3 - X3) = target_c fixed"""
    for it in range(30):
        F = S9.residual(Y)
        Jy = S9.jacobian(Y)
        C = np.zeros((2, S9.nunk)); C[:, i3] = Q3.T
        c = Q3.T @ (Y[i3] - X[i3]) - target_c
        Afull = np.vstack([Jy, C]); rhs = -np.concatenate([F, c])
        free = np.nonzero(lev >= 3)[0]
        dx, *_ = np.linalg.lstsq(Afull[:, free], rhs, rcond=1e-11)
        Y = Y.copy(); Y[free] += dx
        if np.abs(dx).max() < 1e-13:
            break
    return Y, np.abs(S9.residual(Y)).max()


for eps in (1e-2, 2e-2, 4e-2):
    for dirc in (np.array([1.0, 0.0]), np.array([0.0, 1.0]), np.array([0.7, 0.7])):
        c = eps * dirc
        Y0 = X.copy(); Y0[i3] += Q3 @ c
        Y, res = project(Y0, c)
        d3 = Y[i3] - X[i3]
        off = d3 - Q3 @ (Q3.T @ d3)
        print('eps %.0e dir %s  residual %.1e  in-plane %.3e  off-plane %.3e  ratio/eps^2 %.3f' %
              (eps, dirc, res, np.linalg.norm(Q3.T @ d3), np.linalg.norm(off), np.linalg.norm(off) / eps**2))
