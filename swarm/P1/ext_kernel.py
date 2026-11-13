"""Extended kernel at a symmetric seed: v = (dE, dF) PLUS dLambda(psi,s) (perturbation of W = g_psi,t, i.e.
D varying from line to line) and dc(psi,s) (perturbation of g_st = u.B, i.e. C varying from line to line).
This is the linearised local problem of class (c) of theoremA.md (weak QS, closed-line caveat of C1).
Trivial elements: zeta = alpha(psi) u, i.e. (dE, dF, dLambda, dc) = (0, -alpha' E, alpha' C, 0): K+1 dims on K-jets.
usage: ext_kernel.py Nmax [seed names]
"""
import sys, pickle, itertools, os
import numpy as np
import sympy as sp
from serp import Ser, P
from seed import solovev_seed
from rigid_rank import load_lin, build_matrix, rref_mod_p, SEEDS, monos

PKL = 'swarm/P1/ext_lin.pkl'
psi, s, t = sp.symbols('psi s t')
short = {psi: 'p', s: 's', t: 't'}
idx = [(0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2)]
NEW = ['W', 'W_p', 'W_s', 'W_pp', 'W_ps', 'W_ss', 'C', 'C_p', 'C_s', 'C_pp', 'C_ps', 'C_ss']


def build_symbolic():
    E = sp.Function('E')(psi, s, t); F = sp.Function('F')(psi, s, t)
    b = sp.Function('b')(psi, t); W = sp.Function('W')(psi, s, t); C = sp.Function('C')(psi, s)
    H = (b + F**2) / E
    gi = sp.zeros(3, 3)
    gi[0, 0] = E; gi[0, 1] = gi[1, 0] = F; gi[1, 1] = H
    gi[0, 2] = gi[2, 0] = -(W * E + C * F) / b
    gi[1, 2] = gi[2, 1] = -(W * F + C * H) / b
    gi[2, 2] = (1 + (W**2 * E + 2 * W * C * F + C**2 * H) / b) / b
    gi = gi.applyfunc(sp.cancel)
    g = gi.adjugate().applyfunc(sp.cancel)
    X = (psi, s, t)
    Gam = [[[0] * 3 for _ in range(3)] for _ in range(3)]
    dg = [[[sp.diff(g[i, j], X[k]) for k in range(3)] for j in range(3)] for i in range(3)]
    for k in range(3):
        for i in range(3):
            for j in range(i, 3):
                Gam[k][i][j] = Gam[k][j][i] = sp.cancel(sum(gi[k, l] * (dg[l][i][j] + dg[l][j][i] - dg[i][j][l]) for l in range(3)) / 2)
    rep = {}
    for f, name, vs in [(E, 'E', X), (F, 'F', X), (b, 'b', (psi, t)), (W, 'W', X), (C, 'C', (psi, s))]:
        for order in (2, 1):
            for combo in itertools.combinations_with_replacement(vs, order):
                rep[sp.Derivative(f, *combo)] = sp.Symbol(name + '_' + ''.join(short[v] for v in combo))
        rep[f] = sp.Symbol(name)
    # background relations: no s-dependence, W_t = b_p + P etc.
    bgrel = {sp.Symbol(k): 0 for k in ['W_s', 'W_ps', 'W_ss', 'W_st', 'C_s', 'C_ps', 'C_ss', 'E_s', 'E_ps', 'E_ss', 'E_st',
                                       'F_s', 'F_ps', 'F_ss', 'F_st']}
    bgrel.update({sp.Symbol('W_t'): sp.Symbol('b_p') + sp.Symbol('P'), sp.Symbol('W_tt'): sp.Symbol('b_pt'),
                  sp.Symbol('W_pt'): sp.Symbol('b_pp') + sp.Symbol('P_p'), sp.Symbol('W'): sp.Symbol('w'),
                  sp.Symbol('W_p'): sp.Symbol('w_p')})
    lin = {}
    for m, (i, j) in enumerate(idx):
        val = 0
        for k in range(3):
            val += sp.diff(Gam[k][i][j], X[k]) - sp.diff(Gam[k][i][k], X[j])
            for l in range(3):
                val += Gam[k][k][l] * Gam[l][i][j] - Gam[k][j][l] * Gam[l][i][k]
        num = sp.expand(sp.fraction(sp.cancel(sp.together(val.doit())))[0]).xreplace(rep)
        for jn in NEW:
            d = sp.diff(num, sp.Symbol(jn)).xreplace(bgrel)
            d = sp.expand(d)
            if d != 0:
                lin[(m, jn)] = d
        print('eq', m, 'done', flush=True)
    with open(PKL, 'wb') as fh:
        pickle.dump(lin, fh)
    return lin


AL2 = {'': (0, 0), '_p': (1, 0), '_s': (0, 1), '_pp': (2, 0), '_ps': (1, 1), '_ss': (0, 2)}

if __name__ == '__main__':
    Nmax = int(sys.argv[1]); names = sys.argv[2:] or ['A']
    lin = pickle.load(open(PKL, 'rb')) if os.path.exists(PKL) else build_symbolic()
    keys2 = sorted(lin.keys())
    syms = sorted({str(x) for k in keys2 for x in lin[k].free_symbols})
    f2 = sp.lambdify([sp.Symbol(nm) for nm in syms], [lin[k] for k in keys2], modules=[{}], cse=True)
    lin_fun, keys = load_lin()
    ff = lambda a, k: int(np.prod([a - r for r in range(k)])) if k else 1
    for nm in names:
        bg = solovev_seed(Nmax + 4, *SEEDS[nm], verbose=False)
        co2 = f2(*[bg[x] for x in syms])
        for N in range(5, Nmax + 1):
            M, cols = build_matrix(bg, N, lin_fun, keys)
            # rows as in build_matrix
            rowmaps, nrow = {}, 0
            dmax = {m: (N - 1 if m == 5 else N - 2) for m in range(6)}
            for m in range(6):
                rm = -np.ones((N + 1, N + 1, N + 1), dtype=np.int64)
                for mono in monos(dmax[m]):
                    rm[mono] = nrow; nrow += 1
                rowmaps[m] = rm
            cols2 = [(i, j) for d in range(N + 1) for i in range(d + 1) for j in [d - i]]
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
            full = np.concatenate([M, X2], axis=1)
            deg = np.array([sum(c) for c in cols] * 2 + [sum(c) for c in cols2] * 2)
            order = np.argsort(-deg, kind='stable')
            r, piv, _ = rref_mod_p(full[:, order].copy())
            free = sorted(set(range(full.shape[1])) - set(piv))
            fd = deg[order][free]
            print(f'seed {nm} N={N}: extended kernel dim {full.shape[1] - r}; projection dims K=0..N:',
                  [int(np.sum(fd <= K)) for K in range(N + 1)], ' (trivial family: K+1)')
