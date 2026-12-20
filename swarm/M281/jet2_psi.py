"""2-jet smallest singular value along the whole shell psi0 in [0.005, 0.08] (M281), Solov'ev E=1.3, F0=1.8,
n = 2, 3, 4, M = 40 (and M = 56 every fourth point as a resolution check)."""
import sys
import numpy as np
import scipy.linalg as sla
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from jetk import jet_matrix
from linqa import iota_profile
for n in (2, 3, 4):
    for i, psi0 in enumerate(np.linspace(0.005, 0.08, 31)):
        s = sla.svdvals(jet_matrix(n, 40, 2, psi0, 1.3, 1.8))[::-1][:2]
        line = f"n={n} psi0={psi0:.4f} iota={iota_profile(psi0, 1.3, 1.8):.5f} jet2 M40: {s[0]:.3e} {s[1]:.3e}"
        if i % 4 == 0:
            s2 = sla.svdvals(jet_matrix(n, 56, 2, psi0, 1.3, 1.8))[::-1][:2]
            line += f" | M56: {s2[0]:.3e} {s2[1]:.3e}"
        print(line, flush=True)
