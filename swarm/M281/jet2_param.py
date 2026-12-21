"""Does the 2-jet obstruction ever vanish along a parameter line?  (M281)  Smallest singular value of the 1-jet and
2-jet systems (jetk.py) at psi0 = 0.03, n = 2, M = 40, along F0 for several E (and DELTA from the environment)."""
import sys, os
import numpy as np
import scipy.linalg as sla
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from jetk import jet_matrix
from linqa import iota_profile
n = int(sys.argv[1]) if len(sys.argv) > 1 else 2
for E in (1.0, 1.6):
    for F0 in np.linspace(0.6, 4.0, 18):
        s1 = sla.svdvals(jet_matrix(n, 40, 1, 0.03, E, F0))[::-1][:2]
        s2 = sla.svdvals(jet_matrix(n, 40, 2, 0.03, E, F0))[::-1][:2]
        print(f"delta={os.environ.get('M281_DELTA','0')} n={n} E={E} F0={F0:.3f} iota={iota_profile(0.03, E, F0):.4f} "
              f"jet1 {s1[0]:.2e} {s1[1]:.2e} | jet2 {s2[0]:.2e} {s2[1]:.2e}", flush=True)
