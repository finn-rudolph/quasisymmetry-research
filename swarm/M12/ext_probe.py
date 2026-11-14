"""Locate the 'junk' of P1's extended kernel (class (c)) at a symmetric seed.

Builds P1's extended matrix (ext_kernel.py: columns dE, dF (3 vars), dLambda, dc (2 vars (psi,s)); rows: five
second-order Ricci numerators to degree N-2, Raychaudhuri to N-1), exact mod p, and reports
  - rank of the full matrix, kernel projection dims (as P1 R15),
  - the top block T (columns of degree > N-3): its kernel, and how the kernel splits by unknown and degree,
  - the same with the dc columns removed (Boozer form: C a flux function, only D per line).
usage: ext_probe.py N [seed] [noc]
"""
import sys, os, pickle
sys.path.insert(0, 'swarm/P1')
import numpy as np
import sympy as sp
from serp import Ser, P, inv_mod
from seed import solovev_seed
from rigid_rank import load_lin, build_matrix, rref_mod_p, SEEDS, monos

AL2 = {'': (0, 0), '_p': (1, 0), '_s': (0, 1), '_pp': (2, 0), '_ps': (1, 1), '_ss': (0, 2)}


def ff(a, k):
    return int(np.prod([a - r for r in range(k)])) if k else 1


def load_ext():
    lin = pickle.load(open('swarm/P1/ext_lin.pkl', 'rb'))
    keys2 = sorted(lin.keys())
    syms = sorted({str(x) for k in keys2 for x in lin[k].free_symbols})
    f2 = sp.lambdify([sp.Symbol(nm) for nm in syms], [lin[k] for k in keys2], modules=[{}], cse=True)
    return f2, keys2, syms


def build_ext(bg, N, lin_fun, keys, f2, keys2, syms, with_c=True):
    """Return full matrix and column metadata list of (comp, mono) with comp in 'E','F','L','c'."""
    M, cols = build_matrix(bg, N, lin_fun, keys)
    co2 = f2(*[bg[x] for x in syms])
    rowmaps, nrow = {}, 0
    dmax = {m: (N - 1 if m == 5 else N - 2) for m in range(6)}
    for m in range(6):
        rm = -np.ones((N + 1, N + 1, N + 1), dtype=np.int64)
        for mono in monos(dmax[m]):
            rm[mono] = nrow; nrow += 1
        rowmaps[m] = rm
    assert nrow == M.shape[0]
    cols2 = [(i, d - i) for d in range(N + 1) for i in range(d + 1)]
    X2 = np.zeros((nrow, 2 * len(cols2)), dtype=np.int64)
    for (m, jn), cser in zip(keys2, co2):
        comp = 0 if jn[0] == 'W' else 1
        al = AL2[jn[1:]]
        if isinstance(cser, int):
            cser = Ser.const(cser, bg['E'].n)
        for ci, (i, j) in enumerate(cols2):
            if i < al[0] or j < al[1]:
                continue
            fac = ff(i, al[0]) * ff(j, al[1]) % P
            i0, j0 = i - al[0], j - al[1]
            A = dmax[m] - (i0 + j0)
            if A < 0:
                continue
            rows = rowmaps[m][i0:i0 + A + 1, j0, 0:A + 1]
            blk = cser.a[:A + 1, :A + 1]
            ok = rows >= 0
            col = comp * len(cols2) + ci
            X2[rows[ok], col] = (X2[rows[ok], col] + fac * blk[ok]) % P
    meta = [('E', c) for c in cols] + [('F', c) for c in cols] + [('L', (i, j, 0)) for (i, j) in cols2]
    mats = [M, X2[:, :len(cols2)]]
    if with_c:
        meta += [('c', (i, j, 0)) for (i, j) in cols2]
        mats.append(X2[:, len(cols2):])
    return np.concatenate(mats, axis=1), meta


def kernel_mod_p(A):
    """Basis of the right kernel of A mod p (rows of the returned array)."""
    nr, nc = A.shape
    r, piv, R = rref_mod_p(A.copy())
    free = [c for c in range(nc) if c not in set(piv)]
    K = np.zeros((len(free), nc), dtype=np.int64)
    for a, f in enumerate(free):
        K[a, f] = 1
        for i, pc in enumerate(piv):
            K[a, pc] = (-R[i, f]) % P
    return K


def rank_p(A):
    if A.shape[1] == 0 or A.shape[0] == 0:
        return 0
    return rref_mod_p(A.copy())[0]


if __name__ == '__main__':
    N = int(sys.argv[1]); nm = sys.argv[2] if len(sys.argv) > 2 else 'A'
    with_c = not (len(sys.argv) > 3 and sys.argv[3] == 'noc')
    lin_fun, keys = load_lin()
    f2, keys2, syms = load_ext()
    bg = solovev_seed(N + 4, *SEEDS[nm], verbose=False)
    full, meta = build_ext(bg, N, lin_fun, keys, f2, keys2, syms, with_c)
    deg = np.array([sum(m[1]) for m in meta])
    comp = np.array([m[0] for m in meta])
    nc = full.shape[1]
    r = rank_p(full)
    print(f'seed {nm} N={N} with_c={with_c}: {full.shape[0]} rows, {nc} cols, rank {r}, kernel {nc - r}')
    # projection dims (kernel elements with zero K-jet)
    proj = []
    for K in range(N + 1):
        hi = deg > K
        rT = rank_p(full[:, hi])
        kT = int(hi.sum()) - rT
        proj.append((nc - r) - kT)
    print('  projection dims K=0..N:', proj, ' (relabelling family: K+1)')
    for top in (1, 2, 3, 4):
        hi = deg > N - top
        T = full[:, hi]
        rT = rank_p(T)
        print(f'  top {top} degree blocks: cols {int(hi.sum())}, rank {rT}, kernel {int(hi.sum()) - rT}')
    # composition of ker T (top 3 blocks) by unknown and degree
    hi = np.where(deg > N - 3)[0]
    KT = kernel_mod_p(full[:, hi])
    print('  ker T (3 blocks) dim', KT.shape[0])
    for cmp in ('E', 'F', 'L', 'c'):
        for d in (N - 2, N - 1, N):
            sel = [a for a, h in enumerate(hi) if comp[h] == cmp and deg[h] == d]
            if not sel:
                continue
            print(f'    support: comp {cmp} deg {d}: rank of ker T restricted = {rank_p(KT[:, sel].T.copy())}')
    # kernels of T with some unknowns switched off
    for drop in (('L', 'c'), ('c',), ('E', 'F')):
        keep = [h for h in hi if comp[h] not in drop]
        if not keep:
            continue
        rk = rank_p(full[:, keep])
        print(f'  ker T without {drop}: {len(keep) - rk}')
