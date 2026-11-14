"""P1's Theorem-A rank criterion at RATIONAL axisymmetric vacuum seeds (integer Cauchy data; p' = 0, FF' = 0),
so that the mod-p rank is a lower bound for the rank over Q at that explicit seed.  Seed: Psi(R,Z) = Phi(R^2, Z)
with Delta* Psi = 0, Cauchy data at Z = Z0: Phi(s, Z0) = sum f_k (s - R0^2)^k (k>=1), Phi_Z(s, Z0) = sum g_k (s-R0^2)^k,
toroidal field f0/R.  B = grad Psi x grad phi + f0 grad phi is a vacuum field (curl B = 0 iff Delta* Psi = 0, F const).
usage: vac_seeds_rational.py Nmax"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'L3'))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'P1'))
import numpy as np
from gs_seed import gs_seed, P
from turning import report
from rigid_rank import load_lin

Nmax = int(sys.argv[1])
lin_fun, keys = load_lin()
seeds = {'V1': [1, 0, [1, 2, 0], [1, 0, 0], [0], [0], 1],
         'V2': [2, 1, [1, -1, 3], [2, 1, -1], [0], [0], 3],
         'V3': [1, 0, [3, 0, 1], [0, 1, 0], [0], [0], 2]}
for name, par in seeds.items():
    bg = gs_seed(Nmax + 4, *par)
    low = [int(i + j) for i, j in np.argwhere(bg['P'].a % P)]
    print(f'{name}: R0,Z0={par[0]},{par[1]} f={par[2]} g={par[3]} f0={par[6]}; p\' series zero below degree '
          f'{min(low) if low else "inf"} (needed: {Nmax + 2})', flush=True)
    report(bg, Nmax, lin_fun, keys, Nmin=5)
