"""Scan one Solov'ev parameter over F_p (P1_PRIME, e.g. 101): per-surface 2D criterion (surface_2d.py, depth N)
versus L3's 3D accidents (rank M_6 < 163).  Prints the parameter values where the per-surface system keeps a
kernel vector of degree <= N-4 (criterion fails) and where the 3D rank drops.
usage: P1_PRIME=101 surface_scan.py seed param N"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'P1'))
import numpy as np
from serp import P
from rigid_rank import load_lin, rref_mod_p, build_matrix, SEEDS
from seed import solovev_seed
from surface_2d import surface_ops2, jet2
names = ['c1', 'c2', 'c3', 'c4', 'f0', 'R0', 'Z0']
seed, which, N = sys.argv[1], sys.argv[2], int(sys.argv[3])
lin_fun, keys = load_lin()
n = N + 4
fail, drop3, gen = [], [], {}
for lam in range(P):
    par = list(SEEDS[seed]); par[names.index(which)] = str(lam)
    try:
        bg = solovev_seed(n + 2, *par, verbose=False)
    except (ZeroDivisionError, AssertionError):
        continue
    surf, nm, _ = surface_ops2(bg, lin_fun, keys, n)
    M, cols = jet2(surf, N, n)
    deg = np.array([sum(c) for c in cols] * 4)
    order = np.argsort(-deg, kind='stable')
    r, piv, _ = rref_mod_p(M[:, order].copy())
    fd = deg[order][sorted(set(range(M.shape[1])) - set(piv))]
    low = int(np.sum(fd <= N - 4))
    if low:
        fail.append((lam, low))
    M3, _ = build_matrix(bg, 6, lin_fun, keys)
    r3, _, _ = rref_mod_p(M3.copy())
    gen[r3] = gen.get(r3, 0) + 1
    if r3 < 163:
        drop3.append((lam, r3))
print(f'p={P} seed {seed} {which}: per-surface N={N} fails (kernel at degree <= N-4) at {fail}')
print(f'   3D rank M_6 histogram {gen}; drops at {drop3}')
