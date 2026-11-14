"""Kernel of the top block Q_N of P1's M_N: columns of degree N-1 and N, rows of the two top degrees.
dim ker Q_N - 5 = number of 'accident' truncation vectors (supported on degrees N-1, N).
usage: topblock.py Nmin Nmax c1 c2 c3 c4 f0 R0 Z0
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'P1'))
import numpy as np
from serp import P
from rigid_rank import load_lin, build_matrix, rref_mod_p, monos
from seed import solovev_seed


def top_block(M, N, cols):
    nc = len(cols)
    deg = np.array([sum(c) for c in cols] * 2)
    csel = np.nonzero(deg >= N - 1)[0]
    # row degrees: rows are built per equation m, monomials of degree <= dmax[m] in order
    rdeg = []
    for m in range(6):
        dmax = N - 1 if m == 5 else N - 2
        rdeg += [sum(mo) for mo in monos(dmax)]
    rdeg = np.array(rdeg)
    rtop = np.array([N - 1 if i >= len(rdeg) - len(monos(N - 1)) else N - 2 for i in range(len(rdeg))])
    rsel = np.nonzero(rdeg >= rtop - 1)[0]
    assert not np.any(M[np.ix_(np.setdiff1d(np.arange(M.shape[0]), rsel), csel)]), 'top columns hit low rows'
    return M[np.ix_(rsel, csel)]


if __name__ == '__main__':
    Nmin, Nmax = int(sys.argv[1]), int(sys.argv[2]); par = sys.argv[3:10]
    lin_fun, keys = load_lin()
    bg = solovev_seed(Nmax + 4, *par, verbose=False)
    for N in range(Nmin, Nmax + 1):
        M, cols = build_matrix(bg, N, lin_fun, keys)
        Q = top_block(M, N, cols)
        r, _, _ = rref_mod_p(Q.copy())
        print(f'N={N}: Q {Q.shape}, rank {r}, kernel {Q.shape[1] - r}')
