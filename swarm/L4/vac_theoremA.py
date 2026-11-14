"""P1's Theorem-A criterion (rank of M_N, projection of the kernel onto low jets) at random AXISYMMETRIC VACUUM jets:
P1's adapted-coordinate normal form with p' = 0 and C' = 0 (D = 0) is exactly the vacuum normal form
(beta = B^flat = d chi, w_t = b_psi).  Seeds from L3's gs_seed.py with pco = qco = 0 (Delta* Psi = 0, F = f0 const),
random Cauchy data.  P holds iff the projection onto 0-jets is 0 ('proj K=0' entry = 0) -- compare L3's generic
[2,2,2,2,2,7] at N=5, rank 163 at N=6.   usage: vac_theoremA.py Nmax nseeds"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'L3'))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'P1'))
import numpy as np
from gs_seed import gs_seed, P
from turning import report
from rigid_rank import load_lin

Nmax = int(sys.argv[1]); ns = int(sys.argv[2])
lin_fun, keys = load_lin()
rng = np.random.default_rng(int(os.environ.get('SEED', '5')))
r = lambda: int(rng.integers(1, P))
for k in range(ns):
    par = [r(), r(), [r(), r(), r()], [r(), r(), r()], [0], [0], r()]
    bg = gs_seed(Nmax + 4, *par)
    print(f'vacuum seed {k}: p\' = {int(bg["P_p"].a[0,0]) if "P_p" in bg else "?"}, pressure jet zero: '
          f'{not np.any(bg["P"].a % P)}', flush=True)
    report(bg, Nmax, lin_fun, keys, Nmin=5)
