"""Kernel of the linearised conditions Phi_2, ..., Phi_2M on the stellarator-symmetric slice at a symmetric Killing jet.
The Killing symmetric family has dimension 5 in the 9 slice variables (k, tau0, beta, and one real parameter each for
the sextupole and octupole).  An extra kernel direction = a first-order non-Killing symmetric deformation."""
import sys
import numpy as np
from r4_test import load
import r4_sym
from r4_sym import Sys, mfun

polys = load()
y0 = np.array([1.0, 7 / 5, 1 / 5, -2 / 5, -21 / 25, -6881 / 1250, 3 / 10, -43101 / 2500, 1 / 2], dtype=complex)
for Mval in (6, 8, 10):
    r4_sym.M = Mval
    r4_sym.NTOP = 2 * Mval + 6
    S = Sys(polys, 0.0, r=0.6)
    F0 = S.F(y0[None, :])[0]
    Jm = S.jac(y0).real
    JPhi = Jm[:Mval]                       # rows: Phi_2..Phi_2M ; last row is the normalisation m
    sv = np.linalg.svd(JPhi, compute_uv=False)
    print("M=%d: |Phi_even| at the Killing point: %.1e, m = %.1e; singular values of d(Phi_2..Phi_%d)/dy: %s" % (
        Mval, np.abs(F0[:Mval]).max(), abs(F0[-1]), 2 * Mval, np.array2string(sv / sv[0], precision=2)))
    rank = int((sv / sv[0] > 1e-7).sum())
    print("      numerical rank %d  ->  kernel dimension %d (Killing symmetric family: 5)" % (rank, 9 - rank))
    Vh = np.linalg.svd(JPhi)[2]
    ker = Vh[rank:]
    # direction of grad m restricted to the kernel: is there a kernel vector with dm != 0 ?
    gm = Jm[Mval]
    print("      max |dm(v)| over unit kernel vectors: %.3e" % np.linalg.norm(ker @ gm))
