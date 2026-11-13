"""Kernel projections for one seed given on the command line: one_seed.py Nmax c1 c2 c3 c4 f0 R0 Z0"""
import sys
import numpy as np
from serp import P
from rigid_rank import load_lin, build_matrix, rref_mod_p
from seed import solovev_seed
Nmax = int(sys.argv[1]); par = sys.argv[2:9]
lin_fun, keys = load_lin()
bg = solovev_seed(Nmax + 4, *par, verbose=False)
for NN in range(5, Nmax + 1):
    M, cols = build_matrix(bg, NN, lin_fun, keys)
    nc = len(cols)
    deg = np.array([sum(c) for c in cols] * 2)
    order = np.argsort(-deg, kind='stable')
    r, piv, _ = rref_mod_p(M[:, order].copy())
    free = sorted(set(range(2 * nc)) - set(piv))
    fd = deg[order][free]
    print(f'p={P} N={NN}: kernel dim {2*nc - r}; projection dims K=0..N: ', [int(np.sum(fd <= K)) for K in range(NN + 1)])
