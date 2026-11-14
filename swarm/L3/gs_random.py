"""P1's criterion at random general axisymmetric (GS) jets mod P, and at random jets forced onto
b_t = 0 (turning point, no reflection symmetry) or J.B = 0 (with C != 0).
usage: gs_random.py Nmax nseeds [mode ...]   modes: rand, turn, jb0
"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from gs_seed import gs_seed, P, inv_mod
from turning import report
from rigid_rank import load_lin

Nmax = int(sys.argv[1]); ns = int(sys.argv[2]); modes = sys.argv[3:] or ['rand', 'turn', 'jb0']
lin_fun, keys = load_lin()
rng = np.random.default_rng(int(os.environ.get('SEED', '7')))
r = lambda: int(rng.integers(1, P))

def build(par):
    return gs_seed(Nmax + 4, *par)

def solve_affine(par, slot, idx, key):
    """choose par[slot][idx] so that bg[key](x0) = 0 (key affine in that parameter)."""
    vals = []
    for v in (0, 1):
        pp = [list(x) if isinstance(x, list) else x for x in par]
        pp[slot][idx] = v
        bg = gs_seed(4, *pp)
        vals.append(key(bg))
    a0, a1 = vals
    slope = (a1 - a0) % P
    pp = [list(x) if isinstance(x, list) else x for x in par]
    pp[slot][idx] = (-a0) * inv_mod(slope) % P
    bg = gs_seed(4, *pp)
    assert key(bg) % P == 0
    return pp

for k in range(ns):
    par = [r(), r(), [r(), r(), r()], [r(), r(), r()], [r(), r()], [r(), r()], r()]
    for mode in modes:
        if mode == 'rand':
            pp = par
        elif mode == 'turn':   # b_t(x0) = 0 via f_2
            pp = solve_affine(par, 2, 1, lambda bg: int(bg['b_t'].a[0, 0]))
        elif mode == 'jb0':    # J.B = -C - C_p b = 0 via phi_0
            pp = solve_affine(par, 5, 0, lambda bg: int((-bg['C'].a[0, 0] - bg['C_p'].a[0, 0] * bg['b'].a[0, 0]) % P))
        elif mode == 'crit':   # grad P = 0 at x0: p' + b_psi/2 = 0 and b_t = 0, via (f_2, g_1)
            def vals(a, c):
                pp = [list(x) if isinstance(x, list) else x for x in par]
                pp[2][1] = a; pp[3][1] = c
                bg = gs_seed(4, *pp)
                return np.array([(2 * int(bg['P'].a[0, 0]) + int(bg['b_p'].a[0, 0])) % P, int(bg['b_t'].a[0, 0]) % P]), pp
            v0, _ = vals(0, 0); v1, _ = vals(1, 0); v2, _ = vals(0, 1)
            A = np.array([(v1 - v0) % P, (v2 - v0) % P]).T  # columns: d/d f2, d/d g1
            det = int((A[0, 0] * A[1, 1] - A[0, 1] * A[1, 0]) % P)
            di = inv_mod(det)
            rhs = (-v0) % P
            a = int((A[1, 1] * rhs[0] - A[0, 1] * rhs[1]) % P * di % P)
            c = int((-A[1, 0] * rhs[0] + A[0, 0] * rhs[1]) % P * di % P)
            vv, pp = vals(a, c)
            assert not vv.any()
        print(f'seed {k} mode {mode}', flush=True)
        report(build(pp), Nmax, lin_fun, keys, Nmin=5)
