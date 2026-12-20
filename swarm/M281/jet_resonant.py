"""Jet test on the resonant torus iota(psi0) = p/q (M281).  usage: jet_resonant.py n p q E F0 lo hi"""
import sys
import numpy as np
import scipy.linalg as sla
from scipy.optimize import brentq
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from jetk import jet_matrix
from linqa import iota_profile
n, p, q = (int(v) for v in sys.argv[1:4])
E, F0, lo, hi = (float(v) for v in sys.argv[4:8])
psi0 = brentq(lambda s: iota_profile(s, E, F0) - p / q, lo, hi, xtol=1e-14)
print(f"resonant torus psi0={psi0:.12f} iota={iota_profile(psi0, E, F0):.12f}")
for dpsi in (0.0, 1e-3, 3e-3):
    for j in (1, 2):
        for M in (32, 48):
            sv = sla.svdvals(jet_matrix(n, M, j, psi0 + dpsi, E, F0))[::-1]
            print(f"  n={n} psi0+{dpsi} jet{j} M{M}: " + " ".join("%.2e" % v for v in sv[:4]), flush=True)
