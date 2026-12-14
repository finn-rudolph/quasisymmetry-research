"""Robustness of the mode-1 result of manyper.py against the number of collocation points and the finite-difference
step: part of the curvature forcing outside the range of the mode-1 block, relative to the forcing."""
import numpy as np
from manyper import Prob, modecols

for (M, r0, P) in ((1, 1.0, 6), (2, 1.5, 6), (3, 2.0, 6)):
    for NB in (2 * P + 3, 4 * P + 4, 8 * P + 8):
        for eps in (1e-4, 1e-5, 1e-6, 1e-7):
            Q = Prob(M, r0, P, NB=NB)
            x0 = Q.base()
            Jm = Q.jac(x0, eps=eps)
            f = np.zeros(5 * NB)
            f[4 * NB:] = r0 * np.cos(Q.th)
            B1 = Jm[:, modecols(Q, 1)]
            sv = np.linalg.svd(B1, compute_uv=False)
            d1, *_ = np.linalg.lstsq(B1, -f, rcond=1e-6)
            rr = B1 @ d1 + f
            print(f"M={M} k r0={r0} P={P} NB={NB:3d} eps={eps:.0e}: remainder/|f| = "
                  f"{np.linalg.norm(rr) / np.linalg.norm(f):.6f}; two smallest singular values of the mode-1 block "
                  f"{sv[-2]:.1e} {sv[-1]:.1e}, third smallest {sv[-3]:.3e}")
