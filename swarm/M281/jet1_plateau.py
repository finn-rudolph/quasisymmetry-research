"""Is the small 1-jet singular value a true zero or a tiny positive number?  (M281)
E=1.3, F0=1.8, psi0=0.03, n=2: smallest singular values versus M, oversampling Nq and the scale dref of W1.
A true kernel goes to the round-off floor (rigid motions at n=1 reach 1e-13); a positive value stays put.
(The n=1 rows in jet1_plateau.txt are from a first run with Ns=24, M=64,96; M=128 ran out of memory.)"""
import sys
import numpy as np
import scipy.linalg as sla
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from jetk import jet_matrix
for n in (2,):
    for M in (64, 96):
        for Nqf in (2, 3):
            for dref in (0.003, 0.0006):
                A = jet_matrix(n, M, 1, 0.03, 1.3, 1.8, Nq=Nqf * (2 * M + 1), dref=dref, Ns=16)
                sv = sla.svdvals(A)[::-1]
                print(f"n={n} M={M} Nq={Nqf}x dref={dref}: smallest {sv[0]:.3e} {sv[1]:.3e} {sv[2]:.3e}  "
                      f"max {sv[-1]:.2e}", flush=True)
