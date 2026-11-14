"""E3 step 2: order-by-order solve with lookahead H (M14).

At level l the unknowns X_l..X_{l+H} are solved jointly with all equations of levels l..l+H (exactly affine when
l > H, since products X_i X_j with i, j >= l only enter levels >= 2l); only X_l is kept.  Prints, per level, the
dimension of the admissible X_l (projection of the joint solution space) and whether the joint system is solvable.

usage: explore2.py L H seed
"""
import sys
import numpy as np
from tj import (Jet, Level, level0, solve_affine, invariants0, rank, kernel, P, Rows, Cols, jacobian, residual)

L = int(sys.argv[1]) if len(sys.argv) > 1 else 6
H = int(sys.argv[2]) if len(sys.argv) > 2 else 1
seed = int(sys.argv[3]) if len(sys.argv) > 3 else 0
rng = np.random.default_rng(seed)
J = Jet(L + H + 2)
level0(J, rng)
print('P', P, 'L', L, 'H', H, 'seed', seed, 'u0', J.u0())

for l in range(1, L + 1):
    h = H if l > H else max(0, l - 1)      # exact-affine lookahead
    if l == 1:
        h = 0
    cols = Cols(range(l, l + h + 1))
    rows = Rows(range(l, l + h + 1))
    Jm = jacobian(J, rows, cols)
    r0 = residual(J, rows)
    x, rk, nfree = solve_affine(Jm, (-r0) % P, rng)
    nl = Cols([l]).n
    if x is None:
        print(f'level {l} (lookahead {h}): joint system {Jm.shape} rank {rk}: NOT SOLVABLE')
        break
    K = kernel(Jm)
    proj = rank(K[:nl, :].copy()) if K.shape[1] else 0
    print(f'level {l} (lookahead {h}): joint {Jm.shape} rank {rk}, admissible X_l dim {proj} of {nl}', flush=True)
    Cols([l]).write(J, x[:nl])
    if l == 1:
        tw, k2, dv, kap = invariants0(J)
        print('   twist, kappa.kappa, div n at 0:', tw, k2, dv)
# final check: residuals of all levels <= L
rows = Rows(range(0, L + 1))
res = residual(J, rows)
print('max level checked', L, 'nonzero residual entries:', int(np.count_nonzero(res)))
