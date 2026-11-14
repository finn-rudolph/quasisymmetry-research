"""Per-surface subsystem of P1's linearised operator at a symmetric seed, WITHOUT Fourier in s: 2D (s,t)-jets.
Unknowns e = dE, f = dF, e1 = dE_psi, f1 = dF_psi as polynomials in (s, t) of degree <= N on psi = 0.
Equations: pt, st, tt and the two combinations of pp, ps, ss free of E_pp (see surface_modes.py).
Prints rank and the projection of the kernel on degree <= K.   usage: surface_2d.py seed N [N ...]"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'P1'))
import numpy as np
from serp import P
from rigid_rank import load_lin, rref_mod_p, SEEDS
from seed import solovev_seed
from surface_modes import JMAP, pmul


def surface_ops2(bg, lin_fun, keys, n, psi_row=0):
    args = lin_fun(bg)
    ops = [dict() for _ in range(6)]
    epp = [np.zeros(n + 1, dtype=np.int64) for _ in range(6)]
    for (m, jn), cser in zip(keys, args):
        c = np.array(cser.a[psi_row, :n + 1], dtype=np.int64) % P
        if jn == 'E_pp':
            epp[m] = c
            continue
        key = JMAP[jn]
        ops[m][key] = (ops[m].get(key, 0) + c) % P
    surf, names = [ops[2], ops[4], ops[5]], ['pt', 'st', 'tt']
    for other in (1, 3):
        new = {}
        for key, c in ops[0].items():
            new[key] = (new.get(key, 0) + pmul(epp[other], c, n)) % P
        for key, c in ops[other].items():
            new[key] = (new.get(key, 0) - pmul(epp[0], c, n)) % P
        surf.append(new); names.append('pp*' + ['pp', 'ps', 'pt', 'ss', 'st', 'tt'][other])
    return surf, names, epp


def mon2(N):
    return [(i, d - i) for d in range(N + 1) for i in range(d + 1)]


def jet2(surf, N, n):
    cols = mon2(N); cidx = {c: k for k, c in enumerate(cols)}; nc = len(cols)
    ff = lambda a, k: int(np.prod([a - r for r in range(k)])) % P if k else 1
    rows = []
    for op in surf:
        o = max(dt + ls for (_, dt, ls) in op)
        ridx = {m: k for k, m in enumerate(mon2(N - o))}
        R = np.zeros((len(ridx), 4 * nc), dtype=np.int64)
        for (u, dt, ls), c in op.items():
            for (i, j), ci in cidx.items():
                if i < ls or j < dt:
                    continue
                fac = ff(i, ls) * ff(j, dt) % P
                a = i - ls
                for k in range(0, n + 1):
                    bb = j - dt + k
                    if (a, bb) in ridx and c[k]:
                        R[ridx[(a, bb)], u * nc + ci] = (R[ridx[(a, bb)], u * nc + ci] + fac * c[k]) % P
        rows.append(R)
    return np.vstack(rows), cols


if __name__ == '__main__':
    seed = sys.argv[1]
    lin_fun, keys = load_lin()
    for N in [int(x) for x in sys.argv[2:]]:
        n = N + 4
        bg = solovev_seed(n + 2, *SEEDS[seed], verbose=False)
        surf, names, epp = surface_ops2(bg, lin_fun, keys, n)
        M, cols = jet2(surf, N, n)
        deg = np.array([sum(c) for c in cols] * 4)
        sdeg = np.array([c[0] for c in cols] * 4)
        order = np.argsort(-deg, kind='stable')
        r, piv, _ = rref_mod_p(M[:, order].copy())
        free = sorted(set(range(M.shape[1])) - set(piv))
        fd = deg[order][free]
        proj = [int(np.sum(fd <= K)) for K in range(N + 1)]
        print(f'seed {seed} N={N}: {M.shape[0]}x{M.shape[1]} rank {r} kernel {M.shape[1]-r}; proj deg<=K: {proj}',
              ' E_pp coeff at x0 (pp,ps,ss):', [int(epp[m][0]) for m in (0, 1, 3)])
