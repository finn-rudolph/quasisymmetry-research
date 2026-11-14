"""Is the top-block accident set A = {dim ker Q_N >= 6} a hypersurface in the space of ALL low jets
(no flatness), or only on symmetric solution jets?  Scan one parameter over F_p (p = P1_PRIME, e.g. 101) along
random one-parameter families of s-independent backgrounds and count parameter values with dim ker Q_N >= 6.
usage: P1_PRIME=101 topfree.py MODE N nfam [seed]     MODE: rand2d (no flatness), gs (GS control)
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'P1'))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'L3'))
import numpy as np
from serp import Ser, P, inv_mod
from rigid_rank import load_lin, build_matrix, rref_mod_p
from topblock import top_block

mode, N, nfam = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
seed = int(sys.argv[4]) if len(sys.argv) > 4 else 1
rng = np.random.default_rng(seed)
lin_fun, keys = load_lin()
n = N + 4


def rser(n, only_psi=False, nz0=True):
    a = rng.integers(0, P, size=(n + 1, n + 1)).astype(np.int64)
    if only_psi:
        a[:, 1:] = 0
    a[~Ser.mask(n)] = 0
    if nz0 and a[0, 0] == 0:
        a[0, 0] = 1
    return Ser(a, n)


def bg_from(E, F, b, w0, C, Pp):
    w = w0 + (b.d(0) + Pp).integ(1)
    z = Ser.const(0, n)
    return {'E': E, 'E_p': E.d(0), 'E_s': z, 'E_t': E.d(1), 'E_pp': E.d(0).d(0), 'E_ps': z, 'E_pt': E.d(0).d(1),
            'E_ss': z, 'E_st': z, 'E_tt': E.d(1).d(1),
            'F': F, 'F_p': F.d(0), 'F_s': z, 'F_t': F.d(1), 'F_pp': F.d(0).d(0), 'F_ps': z, 'F_pt': F.d(0).d(1),
            'F_ss': z, 'F_st': z, 'F_tt': F.d(1).d(1),
            'b': b, 'b_p': b.d(0), 'b_t': b.d(1), 'b_pp': b.d(0).d(0), 'b_pt': b.d(0).d(1), 'b_tt': b.d(1).d(1),
            'w': w, 'w_p': w.d(0), 'C': C, 'C_p': C.d(0), 'C_pp': C.d(0).d(0), 'P': Pp, 'P_p': Pp.d(0)}


def kerQ(bg):
    M, cols = build_matrix(bg, N, lin_fun, keys)
    Q = top_block(M, N, cols)
    rk, _, _ = rref_mod_p(Q.copy())
    return Q.shape[1] - rk


for fam in range(nfam):
    if mode == 'rand2d':
        E, F, b, w0 = rser(n), rser(n), rser(n), rser(n, only_psi=True)
        C, Pp = rser(n, only_psi=True), rser(n, only_psi=True)
        # direction: a random combination of third-order coefficients of E, F, b (affine parameter)
        X = [np.zeros((n + 1, n + 1), dtype=np.int64) for _ in range(3)]
        for Xi in X:
            for (i, j) in [(3, 0), (2, 1), (1, 2), (0, 3)]:
                Xi[i, j] = rng.integers(0, P)
        hits = []
        for t in range(P):
            E1 = Ser((E.a + t * X[0]) % P, n); F1 = Ser((F.a + t * X[1]) % P, n); b1 = Ser((b.a + t * X[2]) % P, n)
            k = kerQ(bg_from(E1, F1, b1, w0, C, Pp))
            if k != 5:
                hits.append((t, k))
        print(f'{mode} fam {fam}: values with dim ker Q_{N} != 5: {hits}', flush=True)
    elif mode == 'gs':
        from gs_seed import gs_seed
        r = lambda: int(rng.integers(1, P))
        base = [r(), r(), [r(), r(), r()], [r(), r(), r()], [r(), r()], [r(), r()], r()]
        hits = []
        for t in range(P):
            par = [list(x) if isinstance(x, list) else x for x in base]
            par[3][2] = t
            try:
                bg = gs_seed(n, *par)
            except (ZeroDivisionError, AssertionError):
                hits.append((t, 'degenerate')); continue
            k = kerQ(bg)
            if k != 5:
                hits.append((t, k))
        print(f'{mode} fam {fam}: values with dim ker Q_{N} != 5: {hits}', flush=True)
