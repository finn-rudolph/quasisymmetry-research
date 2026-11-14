"""E3 step 1: symbol ranks per level, and whether random lower data satisfy the level-l conditions (M14)."""
import sys
import numpy as np
from tj import Jet, Level, level0, solve_affine, invariants0, rank, left_kernel, P

L = int(sys.argv[1]) if len(sys.argv) > 1 else 6
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 0
rng = np.random.default_rng(seed)
J = Jet(L + 2)
level0(J, rng)
u0, S0, n0 = J.u0(), J.S0(), J.n0()
print('P', P, 'u0', u0)
for l in range(1, L + 1):
    lev = Level(l)
    M = lev.symbol(u0, S0, n0)
    r = rank(M)
    W = left_kernel(M)
    b = lev.rhs(J)
    # conditions = W b
    cond = (W @ b) % P
    # split: which cokernel vectors live only on Ed_z rows / Ea rows (automatic) ?
    x, rr, nf = solve_affine(M, (-b) % P, rng)
    ok = x is not None
    print(f'level {l}: rows {M.shape[0]} cols {M.shape[1]} rank {r} coker {M.shape[0]-r} ker {M.shape[1]-r}'
          f'  nonzero conditions {int(np.count_nonzero(cond))}  solvable {ok}')
    if not ok:
        # least: count rank of [M | b] - rank M
        print('   rank jump', rank(np.hstack([M, b[:, None]])) - r)
        break
    lev.write(J, x)
    if l == 1:
        print('   twist, |kappa|^2, div n at 0:', invariants0(J)[:3])
