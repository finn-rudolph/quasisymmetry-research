"""Parameter scan of the smallest generalized singular value of the linear QA operator on a thin shell (M281).
usage: scan.py n K M psi1 psi2 E F0min F0max steps"""
import sys
import numpy as np
import scipy.linalg as sla
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from linqa2 import build_lean
from linqa import iota_profile
n, K, M = (int(v) for v in sys.argv[1:4])
psi1, psi2, E, F0a, F0b = (float(v) for v in sys.argv[4:9])
steps = int(sys.argv[9])
for F0 in np.linspace(F0a, F0b, steps):
    A, Rv, info = build_lean(n, K, M, psi1, psi2, E, F0)
    sv = sla.svdvals(A, overwrite_a=True)[::-1]
    io = iota_profile((psi1 + psi2) / 2, E, F0)
    print(f"F0={F0:.4f} iota_mid={io:.5f} sv: " + " ".join("%.3e" % v for v in sv[:4]), flush=True)
