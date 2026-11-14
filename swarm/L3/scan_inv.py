"""Scan one Solov'ev parameter over all of F_p (env P1_PRIME); at each value compute the kernel of M_N (N=6):
rank, projection of the kernel on low jets, and a list of invariants at x0; report where the rank is not generic
and which invariants vanish there (and where each invariant vanishes).
usage: P1_PRIME=101 scan_inv.py param [seed-name] [N]
"""
import sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'P1'))
import numpy as np
from serp import P
from rigid_rank import load_lin, build_matrix, rref_mod_p, SEEDS
from seed import solovev_seed

names = ['c1', 'c2', 'c3', 'c4', 'f0', 'R0', 'Z0']
which = sys.argv[1]
base = list(SEEDS[sys.argv[2] if len(sys.argv) > 2 else 'A'])
N = int(sys.argv[3]) if len(sys.argv) > 3 else 6
lin_fun, keys = load_lin()

def invariants(bg):
    g = lambda k, i=0, j=0: int(bg[k].a[i, j]) % P
    b, C, D = g('b'), g('C'), g('C_p')
    inv = {k: g(k) for k in ['b', 'b_t', 'b_tt', 'b_p', 'E', 'E_t', 'E_tt', 'E_p', 'F', 'F_t', 'F_p', 'F_tt', 'w', 'C', 'C_p', 'P']}
    inv['JB'] = (-C - D * b) % P
    return inv

res = []
for lam in range(P):
    par = list(base); par[names.index(which)] = str(lam)
    try:
        bg = solovev_seed(N + 4, *par, verbose=False)
    except (ZeroDivisionError, AssertionError):
        continue
    M, cols = build_matrix(bg, N, lin_fun, keys)
    nc = len(cols)
    deg = np.array([sum(c) for c in cols] * 2)
    order = np.argsort(-deg, kind='stable')
    r, piv, _ = rref_mod_p(M[:, order].copy())
    free = sorted(set(range(2 * nc)) - set(piv))
    fd = deg[order][free]
    proj = [int(np.sum(fd <= K)) for K in range(N + 1)]
    res.append((lam, r, proj, invariants(bg)))
gen = max(r for _, r, _, _ in res)
print(f'p={P} param={which} N={N}: {len(res)} seeds, generic rank {gen}')
zeros = {k: [lam for lam, _, _, inv in res if inv[k] == 0] for k in res[0][3]}
print('zeros of invariants:', {k: v for k, v in zeros.items() if v})
for lam, r, proj, inv in res:
    if r < gen:
        z = [k for k, v in inv.items() if v == 0]
        print(f'  {which}={lam}: rank {r} proj {proj} vanishing: {z}')
