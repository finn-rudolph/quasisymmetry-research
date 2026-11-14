"""Per-surface 2D rigidity (surface_2d.py) at a turning point of b along the line: seed A with Z0 = 0
(b_t = 0 at the base point: there xi_P is normal to the surface, the surface is characteristic at x0).
usage: surface_turning.py N [N ...]"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'P1'))
import numpy as np
from rigid_rank import load_lin, rref_mod_p, SEEDS
from seed import solovev_seed
from surface_2d import surface_ops2, jet2
lin_fun, keys = load_lin()
par = list(SEEDS['A']); par[6] = '0'
for N in [int(x) for x in sys.argv[1:]]:
    n = N + 4
    bg = solovev_seed(n + 2, *par, verbose=False)
    print('b_t at x0:', int(bg['b_t'].a[0, 0]), ' b_tt:', int(bg['b_tt'].a[0, 0]))
    surf, names, _ = surface_ops2(bg, lin_fun, keys, n)
    M, cols = jet2(surf, N, n)
    deg = np.array([sum(c) for c in cols] * 4)
    order = np.argsort(-deg, kind='stable')
    r, piv, _ = rref_mod_p(M[:, order].copy())
    free = sorted(set(range(M.shape[1])) - set(piv))
    fd = deg[order][free]
    print(f'turning point Z0=0 N={N}: rank {r}; proj deg<=K: {[int(np.sum(fd <= K)) for K in range(N + 1)]}', flush=True)
