"""Scan of the per-torus j-jet test (jetk.py) over tori, modes and Solov'ev parameters (M281).
For each (E, F0, psi0, n): smallest singular values of the 1-jet and 2-jet systems at M = 32 and M = 48.
A kernel shows as a value that falls by orders of magnitude from M = 32 to 48; a gap as a value that stays."""
import sys
import numpy as np
import scipy.linalg as sla
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from jetk import jet_matrix
from linqa import iota_profile
cases = [(1.3, 1.8), (1.0, 1.0), (1.8, 2.6)]
if len(sys.argv) > 1:
    cases = [tuple(float(v) for v in a.split(',')) for a in sys.argv[1:]]
for E, F0 in cases:
    for psi0 in (0.01, 0.03, 0.06):
        for n in (1, 2, 3, 4, 6):
            out = []
            for j in (1, 2):
                for M in (32, 48):
                    sv = sla.svdvals(jet_matrix(n, M, j, psi0, E, F0))[::-1]
                    out.append(sv[:3])
            io = iota_profile(psi0, E, F0)
            f = lambda a: " ".join("%.1e" % v for v in a)
            print(f"E={E} F0={F0} psi0={psi0} iota={io:.4f} n={n} | jet1 M32: {f(out[0])} M48: {f(out[1])} "
                  f"| jet2 M32: {f(out[2])} M48: {f(out[3])}", flush=True)
