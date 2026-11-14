"""Kernel projections of P1's M_N at Solov'ev seeds, with the exceptional quantities at the base point.
usage: turning.py Nmax c1 c2 c3 c4 f0 R0 Z0
Prints C, D (= C_p in the normalised label), J.B = -C - D b, b_t (= B.grad|B|^2 in adapted coords) at x0,
then for N = 5..Nmax: kernel dim and dims of projections onto K-jets.
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'P1'))
import numpy as np
from serp import P
from rigid_rank import load_lin, build_matrix, rref_mod_p
from seed import solovev_seed

def sym(a):
    a = int(a) % P
    return a if a <= P // 2 else a - P

def report(bg, Nmax, lin_fun, keys, Nmin=5):
    C = bg['C'].a[0, 0]; D = bg['C_p'].a[0, 0]; b = bg['b'].a[0, 0]
    JB = (-C - D * b) % P
    print(f'  C={sym(C)} D={sym(D)} JB={sym(JB)} b_t={sym(bg["b_t"].a[0,0])} b_tt={sym(bg["b_tt"].a[0,0])}')
    out = {}
    for NN in range(Nmin, Nmax + 1):
        M, cols = build_matrix(bg, NN, lin_fun, keys)
        nc = len(cols)
        deg = np.array([sum(c) for c in cols] * 2)
        order = np.argsort(-deg, kind='stable')
        r, piv, _ = rref_mod_p(M[:, order].copy())
        free = sorted(set(range(2 * nc)) - set(piv))
        fd = deg[order][free]
        proj = [int(np.sum(fd <= K)) for K in range(NN + 1)]
        print(f'  N={NN}: rank {r}/{2*nc} kernel {2*nc - r}; proj K=0..N {proj}', flush=True)
        out[NN] = (r, proj)
    return out

if __name__ == '__main__':
    Nmax = int(sys.argv[1]); par = sys.argv[2:9]
    lin_fun, keys = load_lin()
    bg = solovev_seed(Nmax + 4, *par, verbose=False)
    print('seed', par)
    report(bg, Nmax, lin_fun, keys)
