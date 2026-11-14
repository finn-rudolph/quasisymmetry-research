"""Completed-symbol dimensions d_l(h) at data ON the truncated variety (M14).

The joint matrix at level l with lookahead h (levels l..l+h, unknowns X_l..X_{l+h}) depends only on X_{<=h}
(products X_{l+j} X_m enter levels <= l+h only for m <= h - j).  Data: greedy solve with maximal exact lookahead
up to level Lg (explore2's procedure), then d_l(h) for h <= Lg - 1 (data X_{<=h} valid) and l > h.
usage: symb2.py Lg seed [family]
"""
import sys
import numpy as np
from tj import Jet, level0, Rows, Cols, jacobian, residual, kernel, rank, solve_affine, invariants0, P
import families

Lg = int(sys.argv[1]) if len(sys.argv) > 1 else 4
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 0
fam = sys.argv[3] if len(sys.argv) > 3 else None
rng = np.random.default_rng(seed)
N = 2 * Lg + 8


def joint(J, l, h):
    Jl = J.copy()
    Jl.clear_level(l)
    cols = Cols(range(l, l + h + 1))
    rows = Rows(range(l, l + h + 1))
    return jacobian(Jl, rows, cols), residual(Jl, rows)


if fam:
    J = getattr(families, fam)(N)
    print('family', fam)
else:
    J = Jet(N)
    level0(J, rng)
    for l in range(1, Lg + 1):
        h = 0 if l == 1 else l - 1
        Jm, r0 = joint(J, l, h)
        x, rk, nf = solve_affine(Jm, (-r0) % P, rng)
        assert x is not None, f'greedy failed at level {l}'
        Cols([l]).write(J, x[:Cols([l]).n])
    print('greedy data to level', Lg, 'invariants', invariants0(J)[:3])
for h in range(1, Lg + 1):
    out = []
    for l in range(h + 1, h + 5):
        Jm, r0 = joint(J, l, h)
        K = kernel(Jm)
        nl = Cols([l]).n
        out.append(rank(K[:nl, :].copy()) if K.shape[1] else 0)
    print(f'h = {h}: d_l(h) for l = {h+1}..{h+4}: {out}', flush=True)
