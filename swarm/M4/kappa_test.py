"""Test: is L3's 'accident' (rank M_6 = 162 at symmetric jets) the zero set of the involutivity defect
kappa = xi ^ d xi of the real characteristic covector xi_P (transverse part of d(p + b/2))?
In adapted coordinates (psi, s, t), with 2 b xi_P = A dpsi + Bs ds, A = 2 b p' + b b_psi - b_t w, Bs = -C b_t:
    kappa = Bs A_t - A Bs_t = C [ b b_tt (2 p' + b_psi) - b_t^2 p' - b b_t b_psit ]      (w_t = b_psi + p')
usage: P1_PRIME=101 kappa_test.py solovev A f0      or   P1_PRIME=101 SEED=1 kappa_test.py gs 6 0
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'P1'))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'L3'))
import numpy as np
from serp import P

def kappa(bg):
    g = lambda k: int(bg[k].a[0, 0]) % P
    b, bt, btt, bp, bpt, C, pp = g('b'), g('b_t'), g('b_tt'), g('b_p'), g('b_pt'), g('C'), g('P')
    return C * (b * btt % P * ((2 * pp + bp) % P) - bt * bt % P * pp - b * bt % P * bpt) % P

def kappa_direct(bg):
    """same quantity from the series A, Bs themselves (checks the reduction w_t = b_psi + p')."""
    b, w, C = bg['b'], bg['w'], bg['C']
    A = b * bg['P'] * 2 + b * b.d(0) - b.d(1) * w
    Bs = (C * b.d(1)) * (-1)
    k = Bs * A.d(1) - A * Bs.d(1)
    return int(k.a[0, 0]) % P

mode = sys.argv[1]
want_rank = os.environ.get('RANK', '1') == '1'
if want_rank:
    from rigid_rank import load_lin, build_matrix, rref_mod_p
    lin_fun, keys = load_lin()
N = 6
out = []
if mode == 'solovev':
    from rigid_rank import SEEDS
    from seed import solovev_seed
    names = ['c1', 'c2', 'c3', 'c4', 'f0', 'R0', 'Z0']
    base = list(SEEDS[sys.argv[2]]); which = sys.argv[3]
    def make(lam):
        par = list(base); par[names.index(which)] = str(lam)
        return solovev_seed(N + 4, *par, verbose=False)
else:
    from gs_seed import gs_seed
    slot, idx = int(sys.argv[2]), int(sys.argv[3])
    rng = np.random.default_rng(int(os.environ.get('SEED', '1')))
    r = lambda: int(rng.integers(1, P))
    base = [r(), r(), [r(), r(), r()], [r(), r(), r()], [r(), r()], [r(), r()], r()]
    def make(lam):
        par = [list(x) if isinstance(x, list) else x for x in base]
        if isinstance(par[slot], list):
            par[slot][idx] = lam
        else:
            par[slot] = lam
        return gs_seed(N + 4, *par)
kz, acc, nmis = [], [], 0
for lam in range(P):
    try:
        bg = make(lam)
    except (ZeroDivisionError, AssertionError):
        continue
    k1, k2 = kappa(bg), kappa_direct(bg)
    nmis += (k1 != k2)
    if k1 == 0:
        kz.append(lam)
    if want_rank:
        M, cols = build_matrix(bg, N, lin_fun, keys)
        rk, piv, _ = rref_mod_p(M.copy())
        out.append((lam, rk))
print('p =', P, 'mode', sys.argv[1:], ' kappa formula mismatches:', nmis)
print('kappa = 0 at:', kz)
if want_rank:
    gen = max(r for _, r in out)
    print('generic rank', gen, '; rank drops at:', [(l, r) for l, r in out if r < gen])
