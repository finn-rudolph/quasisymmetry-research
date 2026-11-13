"""Exact (mod p) kernel of the linearised flatness operator acting on v = (dE, dF) with (b, w, C, p') fixed.

For a solution y = (E, F) of the normal-form system with lam = 0, v = d_s y satisfies L_y v = 0 exactly
(NOTES R7).  Columns: Taylor coefficients of dE, dF in (psi, s, t), total degree <= N.  Rows: Taylor
coefficients of the five second-order linearised Ricci equations to degree N-2 and of the first-order one
(R_tt, Raychaudhuri) to degree N-1.  ker = 0 mod p  =>  ker = 0 over Q  =>  local rigidity near the seed.

usage: rigid_rank.py N [seed-name]
"""
import sys
import pickle
import itertools
import numpy as np
import sympy as sp
from serp import Ser, P, inv_mod
from seed import solovev_seed

SEEDS = {
    # c1, c2, c3, c4, f0, R0, Z0
    'A': ('13/10', '7/10', '-9/20', '11/100', '19/10', '21/20', '3/10'),
    'B': ('2', '0', '-1/2', '0', '2', '19/20', '1/4'),              # Landreman-type iota seed, F const
    'C': ('-3/5', '11/10', '4/5', '-7/50', '7/5', '6/5', '-2/5'),
    'D': ('1', '1/3', '-2/7', '3/40', '5/3', '9/10', '1/2'),
}
ALPHA = {'': (0, 0, 0), '_p': (1, 0, 0), '_s': (0, 1, 0), '_t': (0, 0, 1), '_pp': (2, 0, 0), '_ps': (1, 1, 0),
         '_pt': (1, 0, 1), '_ss': (0, 2, 0), '_st': (0, 1, 1), '_tt': (0, 0, 2)}


def monos(N):
    return [m for d in range(N + 1) for m in itertools.product(range(d + 1), repeat=3) if sum(m) == d]


def build_matrix(bg, N, lin_fun, lin_keys, eqs=range(6)):
    n = bg['E'].n
    args = lin_fun(bg)
    cols = monos(N)
    ncol = 2 * len(cols)
    rowmaps, nrow = {}, 0
    dmax = {m: (N - 1 if m == 5 else N - 2) for m in eqs}
    for m in eqs:
        rm = -np.ones((N + 1, N + 1, N + 1), dtype=np.int64)
        for mono in monos(dmax[m]):
            rm[mono] = nrow
            nrow += 1
        rowmaps[m] = rm
    M = np.zeros((nrow, ncol), dtype=np.int64)
    ff = lambda a, k: int(np.prod([a - r for r in range(k)])) if k else 1
    for (m, jn), cser in zip(lin_keys, args):
        if m not in rowmaps:
            continue
        comp = 0 if jn[0] == 'E' else 1
        al = ALPHA[jn[1:]]
        ca = cser.a
        for ci, (i, j, k) in enumerate(cols):
            if i < al[0] or j < al[1] or k < al[2]:
                continue
            fac = ff(i, al[0]) * ff(j, al[1]) * ff(k, al[2]) % P
            i0, j0, k0 = i - al[0], j - al[1], k - al[2]
            A = dmax[m] - (i0 + j0 + k0)
            if A < 0:
                continue
            rows = rowmaps[m][i0:i0 + A + 1, j0, k0:k0 + A + 1]
            blk = ca[:A + 1, :A + 1]
            ok = rows >= 0
            col = comp * len(cols) + ci
            M[rows[ok], col] = (M[rows[ok], col] + fac * blk[ok]) % P
    return M, cols


def rref_mod_p(M):
    """Row-reduce mod p; return rank and list of pivot columns (M is overwritten)."""
    M = M % P
    nrow, ncol = M.shape
    r, piv = 0, []
    for c in range(ncol):
        nz = np.nonzero(M[r:, c])[0]
        if len(nz) == 0:
            continue
        k = r + nz[0]
        if k != r:
            M[[r, k]] = M[[k, r]]
        M[r] = M[r] * inv_mod(int(M[r, c])) % P
        others = np.nonzero(M[:, c])[0]
        others = others[others != r]
        if len(others):
            M[others] = (M[others] - M[others, c][:, None] * M[r][None, :]) % P
        piv.append(c)
        r += 1
        if r == nrow:
            break
    return r, piv, M


def load_lin():
    with open('swarm/P1/linop.pkl', 'rb') as fh:
        dat = pickle.load(fh)
    names = dat['syms']
    keys = sorted(dat['lin'].keys())
    f = sp.lambdify([sp.Symbol(nm) for nm in names], [dat['lin'][k] for k in keys], modules=[{}], cse=True)
    return (lambda bg: f(*[bg[nm] for nm in names])), keys


def analyse(bg, N, lin_fun, keys, label=''):
    M, cols = build_matrix(bg, N, lin_fun, keys)
    ncol = M.shape[1]
    r, piv, _ = rref_mod_p(M.copy())
    free = sorted(set(range(ncol)) - set(piv))
    degs = [sum(cols[c % len(cols)]) for c in free]
    hist = {d: degs.count(d) for d in sorted(set(degs))}
    print(f'{label} N={N}: rows {M.shape[0]}, cols {ncol}, rank {r}, kernel dim {ncol - r}; free columns by degree: {hist}')
    return ncol - r, hist


if __name__ == '__main__':
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    names = sys.argv[2:] if len(sys.argv) > 2 else ['A']
    lin_fun, keys = load_lin()
    for nm in names:
        bg = solovev_seed(N + 4, *SEEDS[nm], verbose=False)
        for NN in range(2, N + 1):
            analyse(bg, NN, lin_fun, keys, label='seed ' + nm)
