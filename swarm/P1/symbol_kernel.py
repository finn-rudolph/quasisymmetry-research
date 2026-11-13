"""Dimension of the kernel of the principal symbol (degree-N columns of M_N) at random jet data and at seeds."""
import numpy as np
import pickle
from serp import Ser, P
from seed import solovev_seed
from rigid_rank import load_lin, build_matrix, rref_mod_p, SEEDS

lin_fun, keys = load_lin()
with open('swarm/P1/linop.pkl', 'rb') as fh:
    names = pickle.load(fh)['syms']
rng = np.random.default_rng(7)


def symdim(bg, N):
    M, cols = build_matrix(bg, N, lin_fun, keys)
    deg = np.array([sum(c) for c in cols] * 2)
    H = M[:, deg == N]
    r, _, _ = rref_mod_p(H.copy())
    return H.shape[1] - r


print('random jet data (all 31 jet symbols random in F_p, s-derivatives included):')
for trial in range(6):
    n = 9
    bg = {nm: Ser.const(int(rng.integers(1, P)), n) for nm in names}
    for nm in ('E_ps',):
        bg.setdefault(nm, Ser.const(0, n))
    print('  trial', trial, 'dim g_N for N=3..8:', [symdim(bg, N) for N in range(3, 9)])
print('random data with b_t = 0 (isodynamic point) :')
bg = {nm: Ser.const(int(rng.integers(1, P)), 9) for nm in names}
bg['b_t'] = Ser.const(0, 9)
print('  dim g_N for N=3..8:', [symdim(bg, N) for N in range(3, 9)])
for nm in 'ACDB':
    bg = solovev_seed(12, *SEEDS[nm], verbose=False)
    print('seed', nm, 'dim g_N for N=3..8:', [symdim(bg, N) for N in range(3, 9)])
