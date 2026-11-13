"""Projection of the kernel of M_N onto low-degree jets: eliminate high-degree columns first."""
import sys
import numpy as np
from rigid_rank import load_lin, build_matrix, rref_mod_p, SEEDS
from seed import solovev_seed

N = int(sys.argv[1]); names = sys.argv[2:] or ['A']
lin_fun, keys = load_lin()
for nm in names:
    bg = solovev_seed(N + 4, *SEEDS[nm], verbose=False)
    for NN in range(4, N + 1):
        M, cols = build_matrix(bg, NN, lin_fun, keys)
        nc = len(cols)
        deg = np.array([sum(c) for c in cols] * 2)
        sdeg = np.array([c[1] for c in cols] * 2)
        order = np.argsort(-deg, kind='stable')          # high degree first
        r, piv, _ = rref_mod_p(M[:, order].copy())
        free = sorted(set(range(2 * nc)) - set(piv))
        fd = deg[order][free]
        fs = sdeg[order][free]
        print(f'seed {nm} N={NN}: kernel dim {2*nc - r}; dim of projection to K-jets, K=0..: ',
              [int(np.sum(fd <= K)) for K in range(NN + 1)], ' s-degrees of free cols:', sorted(fs.tolist()))
