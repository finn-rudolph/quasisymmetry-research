"""Per-surface, per-s-mode structure of P1's linearised flatness operator at a symmetric seed.

v = (dE, dF) e^{lam s}; on the surface psi = 0 the unknowns are e = dE, f = dF, e1 = dE_psi, f1 = dF_psi
(functions of t).  Per-surface equations: pt, st, tt (no psi-psi derivative) and two combinations of pp, ps, ss
that eliminate E_pp (F_pp occurs nowhere).  Expand in t at t = 0: rank of the t-jet matrix and projection of its
kernel on low t-degrees, i.e. the dimension of the local per-surface solution space of each mode.
usage: P1_PRIME=... per-surface: surface_modes.py seed Nt lam [lam ...]
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'P1'))
import numpy as np
from serp import P, inv_mod
from rigid_rank import load_lin, rref_mod_p, SEEDS
from seed import solovev_seed

LAB = ['pp', 'ps', 'pt', 'ss', 'st', 'tt']
JMAP = {}
for comp, (base, pbase) in enumerate([('E', 2), ('F', 3)]):
    nm = 'E' if comp == 0 else 'F'
    JMAP[nm] = (comp, 0, 0); JMAP[nm + '_s'] = (comp, 0, 1); JMAP[nm + '_ss'] = (comp, 0, 2)
    JMAP[nm + '_t'] = (comp, 1, 0); JMAP[nm + '_tt'] = (comp, 2, 0); JMAP[nm + '_st'] = (comp, 1, 1)
    JMAP[nm + '_p'] = (pbase, 0, 0); JMAP[nm + '_ps'] = (pbase, 0, 1); JMAP[nm + '_pt'] = (pbase, 1, 0)


def pmul(a, b, n):
    return np.convolve(a, b)[:n + 1] % P


def surface_ops(bg, lin_fun, keys, lam, n):
    """Return per-surface operators: list of dict (unknown, t-order) -> t-series (len n+1)."""
    args = lin_fun(bg)
    ops = [dict() for _ in range(6)]
    epp = [np.zeros(n + 1, dtype=np.int64) for _ in range(6)]
    for (m, jn), cser in zip(keys, args):
        c = np.array(cser.a[0, :n + 1], dtype=np.int64) % P   # psi = 0 row: series in t
        if jn == 'E_pp':
            epp[m] = c
            continue
        u, dt, ls = JMAP[jn]
        c = c * pow(lam, ls, P) % P
        ops[m][(u, dt)] = (ops[m].get((u, dt), 0) + c) % P
    surf = [ops[2], ops[4], ops[5]]
    names = ['pt', 'st', 'tt']
    assert not epp[2].any() and not epp[4].any() and not epp[5].any()
    for other in (1, 3):     # c_other * L_pp - c_pp * L_other
        new = {}
        for key, c in ops[0].items():
            new[key] = (new.get(key, 0) + pmul(epp[other], c, n)) % P
        for key, c in ops[other].items():
            new[key] = (new.get(key, 0) - pmul(epp[0], c, n)) % P
        surf.append(new); names.append('pp*' + LAB[other])
    return surf, names


def jet_matrix(surf, Nt, n):
    ncol = 4 * (Nt + 1)
    rows = []
    for op in surf:
        o = max(dt for (_, dt) in op)
        for deg in range(Nt - o + 1):           # coefficient of t^deg of the equation
            row = np.zeros(ncol, dtype=np.int64)
            for (u, dt), c in op.items():
                # term c(t) * d_t^dt u(t);  u = sum_j x_j t^j ; d^dt t^j = j!/(j-dt)! t^(j-dt)
                for j in range(dt, Nt + 1):
                    k = deg - (j - dt)
                    if 0 <= k <= n:
                        ff = 1
                        for r in range(dt):
                            ff = ff * (j - r) % P
                        row[u * (Nt + 1) + j] = (row[u * (Nt + 1) + j] + ff * c[k]) % P
            rows.append(row)
    return np.array(rows, dtype=np.int64)


if __name__ == '__main__':
    seed = sys.argv[1]; Nt = int(sys.argv[2]); lams = [int(x) for x in sys.argv[3:]]
    n = Nt + 4
    bg = solovev_seed(n + 2, *SEEDS[seed], verbose=False)
    lin_fun, keys = load_lin()
    for lam in lams:
        surf, names = surface_ops(bg, lin_fun, keys, lam % P, n)
        M = jet_matrix(surf, Nt, n)
        deg = np.array(list(range(Nt + 1)) * 4)
        order = np.argsort(-deg, kind='stable')
        r, piv, _ = rref_mod_p(M[:, order].copy())
        free = sorted(set(range(M.shape[1])) - set(piv))
        fd = deg[order][free]
        proj = [int(np.sum(fd <= K)) for K in range(Nt + 1)]
        print(f'seed {seed} lam={lam} Nt={Nt}: {M.shape[0]}x{M.shape[1]} rank {r} kernel {M.shape[1]-r}; '
              f'kernel projected on t-degree<=K: {proj}')
