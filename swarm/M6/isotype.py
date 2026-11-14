"""G3: isodynamic-type points.  General GS jets with b_t = b_tt = ... = d_t^k b = 0 at the base point (|B| constant
to order k along the field line), solved one condition at a time with a parameter of the right order (each
condition affine in it).  Reports rank M_6 (generic 163) and the projection of ker M_6 on degrees <= K.
usage: isotype.py kmax nseeds [N]
"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from mlib import *

kmax, ns = int(sys.argv[1]), int(sys.argv[2])
N = int(sys.argv[3]) if len(sys.argv) > 3 else 6
n = N + 4
rng = np.random.default_rng(int(os.environ.get('SEED', '5')))
r = lambda: int(rng.integers(1, P))
SLOTS = [(2, 1), (3, 2), (3, 3), (3, 4)]     # f_2 -> b_t, g_2 -> b_tt, g_3 -> b_ttt, g_4 -> b_tttt


def bt(bg, k):
    return int(bg['b'].a[0, k]) % P     # coefficient of t^k: d_t^k b / k!


def solve(par, k):
    sl, ix = SLOTS[k - 1]
    vals = []
    for v in (0, 1, 2):
        pp = [list(x) if isinstance(x, list) else x for x in par]; pp[sl][ix] = v
        vals.append(bt(gs_seed(k + 3, *pp), k))
    a0, a1, a2 = vals
    assert (a2 - 2 * a1 + a0) % P == 0, f'condition {k} not affine in slot {sl},{ix}'
    pp = [list(x) if isinstance(x, list) else x for x in par]
    pp[sl][ix] = (-a0) * inv_mod((a1 - a0) % P) % P
    return pp


for s in range(ns):
    par = [r(), r(), [r() for _ in range(8)], [r() for _ in range(8)], [r() for _ in range(5)], [r() for _ in range(5)], r()]
    for k in range(0, kmax + 1):
        if k:
            par = solve(par, k)
        bg = gs_seed(n, *par)
        assert all(bt(bg, j) == 0 for j in range(1, k + 1))
        M, cols = M_of(bg, N)
        K = nullspace(M)
        dg = coldeg(cols)
        proj = [rank(np.array([v[dg <= d] for v in K])) if len(K) else 0 for d in range(N + 1)]
        crit = (2 * int(bg['P'].a[0, 0]) + int(bg['b'].a[1, 0])) % P   # 2p' + b_psi (grad P = 0 iff this and b_t vanish)
        print(f'seed {s} k={k} (b_t..d_t^k b = 0): rank M_{N} {M.shape[1] - len(K)}, kernel {len(K)}, '
              f'proj on deg<=K: {proj}, P holds: {proj[0] == 0}, 2p\'+b_psi != 0: {crit != 0}', flush=True)
