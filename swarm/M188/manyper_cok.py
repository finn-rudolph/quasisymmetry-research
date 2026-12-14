"""Cokernel of the mode-1 block of manyper.py (the solvability condition for the curvature forcing), as Fourier
coefficients.  The left null vector of x-even type is the part of the forcing outside the range.  It is written as
  condition 1:  c_minus e^{i(M-1) th} + c_plus e^{i(M+1) th}   (complex residual phi - e^{i beta})
  conditions 2, 3, 4:  c_2 cos th, c_3 cos th, c_4 cos th
with the L2 pairing on the circle (mean over collocation points), normalized to c_4 = 1.
A family of solutions through the helical one needs  c_4 * (forcing) = 0, so c_4 != 0 is the obstruction; the
other entries are printed to help find the identity behind it."""
import numpy as np
from manyper import Prob, modecols

P = 6
for M in (1, 2, 3):
    for r0 in (0.5, 1.0, 2.0, 4.0):
        Q = Prob(M, r0, P)
        NB = Q.NB
        x0 = Q.base()
        Jm = Q.jac(x0, eps=1e-5)
        f = np.zeros(5 * NB)
        f[4 * NB:] = np.cos(Q.th)
        B1 = Jm[:, modecols(Q, 1)]
        d1, *_ = np.linalg.lstsq(B1, -f, rcond=1e-6)
        c = B1 @ d1 + f                      # projection of f on the left null space
        d = c[:NB] + 1j * c[NB:2 * NB]
        cm = np.mean(d * np.exp(-1j * (M - 1) * Q.th))
        cp = np.mean(d * np.exp(-1j * (M + 1) * Q.th))
        c2, c3, c4 = (2 * np.mean(c[j * NB:(j + 1) * NB] * np.cos(Q.th)) for j in (2, 3, 4))
        chk = abs(c @ B1).max() / np.linalg.norm(c)
        print(f"M={M} k r0={r0}: c_minus = {cm / c4:.6f}, c_plus = {cp / c4:.6f}, c_2 = {c2 / c4:+.6f}, "
              f"c_3 = {c3 / c4:+.6f}, c_4 = 1; |c^T B| / |c| = {chk:.1e}; c_4^2 share of |c|^2 = "
              f"{0.5 * c4 * c4 * NB / (c @ c):.4f}")
