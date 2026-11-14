"""Mechanism check (not a pursuit of the J.B = 0 class): per-surface 2D rigidity (surface_2d.py) at P1's purely
poloidal Solov'ev seeds (C = 0: flux tori are characteristic, xi_P ~ dpsi) and at P1's generic seeds E, F.
usage: surface_pol.py N"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'P1'))
import numpy as np
from rigid_rank import load_lin, rref_mod_p
from seed import solovev_seed
from surface_2d import surface_ops2, jet2
SE = {'Pol1': ('13/10', '0', '-9/20', '11/100', '0', '21/20', '3/10'),
      'Pol2': ('-3/5', '0', '4/5', '-7/50', '0', '6/5', '-2/5'),
      'E': ('7/3', '-5/4', '1/9', '2/11', '3/2', '8/7', '5/13'),
      'F': ('-1/2', '3/7', '5/6', '-1/15', '9/4', '4/3', '-1/6')}
lin_fun, keys = load_lin()
N = int(sys.argv[1]); n = N + 4
for nm, par in SE.items():
    bg = solovev_seed(n + 2, *par, verbose=False)
    surf, names, epp = surface_ops2(bg, lin_fun, keys, n)
    M, cols = jet2(surf, N, n)
    deg = np.array([sum(c) for c in cols] * 4)
    order = np.argsort(-deg, kind='stable')
    r, piv, _ = rref_mod_p(M[:, order].copy())
    free = sorted(set(range(M.shape[1])) - set(piv))
    fd = deg[order][free]
    print(f'{nm} C0={int(bg["C"].a[0,0])} N={N}: rank {r}/{M.shape[0]}; proj deg<=K: {[int(np.sum(fd <= K)) for K in range(N + 1)]}',
          ' E_pp coeffs:', [int(epp[m][0]) for m in (0, 1, 3)], flush=True)
