"""Validate the jet solver on known non-Killing families (M14).

For each family: (1) residual of all equations up to level L must vanish; (2) invariants at 0; (3) with the TRUE
jets for X_{<l}, the admissible dimension of X_l with exact lookahead h = min(H, l-1), and whether solvable.
usage: test_families.py L H
"""
import sys
import numpy as np
from tj import Jet, Rows, Cols, jacobian, residual, solve_affine, kernel, rank, invariants0, P
import families

L = int(sys.argv[1]) if len(sys.argv) > 1 else 6
H = int(sys.argv[2]) if len(sys.argv) > 2 else 3
rng = np.random.default_rng(1)

for name in ['pinch', 'beltrami', 'p1prime']:
    N = L + H + 2
    Jt = getattr(families, name)(N)
    res = residual(Jt, Rows(range(0, L + H + 1)))
    tw, k2, dv, kap = invariants0(Jt)
    S0 = Jt.S0()
    print(f'== {name}: residual nonzero entries {int(np.count_nonzero(res))};  twist {tw} kappa.kappa {k2} div {dv};'
          f'  S0 rank {rank(S0.copy())}', flush=True)
    dims = []
    for l in range(1, L + 1):
        h = min(H, l - 1)
        J = Jt.copy()
        J.clear_level(l)
        cols = Cols(range(l, l + h + 1))
        rows = Rows(range(l, l + h + 1))
        Jm = jacobian(J, rows, cols)
        r0 = residual(J, rows)
        x, rk, nf = solve_affine(Jm, (-r0) % P, rng)
        nl = Cols([l]).n
        K = kernel(Jm)
        proj = rank(K[:nl, :].copy()) if K.shape[1] else 0
        dims.append(proj)
        print(f'  level {l} (h {h}): joint {Jm.shape} rank {rk}, solvable {x is not None}, admissible X_l dim {proj}',
              flush=True)
    print('  dims', dims)
