"""Completed-symbol dimensions at random data (M14).

d_l(h) = dim of the projection onto X_l of the kernel of the joint matrix (levels l..l+h, unknowns X_l..X_{l+h}),
at a random point (lower jets random, no equation imposed).  The kernel does not depend on the right-hand side, so
d_l(h) is the generic fibre dimension of the completed system at level l, seen with lookahead h (exact for l > h).
usage: symb.py lmax hmax seed
"""
import sys
import numpy as np
from tj import Jet, level0, Rows, Cols, jacobian, kernel, rank, P

lmax = int(sys.argv[1]) if len(sys.argv) > 1 else 7
hmax = int(sys.argv[2]) if len(sys.argv) > 2 else 4
seed = int(sys.argv[3]) if len(sys.argv) > 3 else 0
rng = np.random.default_rng(seed)
N = lmax + hmax + 2
J = Jet(N)
level0(J, rng)
# random lower jets (all levels): X_l random for l >= 1
for l in range(1, N):
    c = Cols([l])
    c.write(J, rng.integers(0, P, size=c.n))
print('seed', seed, 'P', P)
for l in range(2, lmax + 1):
    out = []
    for h in range(0, min(hmax, l - 1) + 1):
        Jl = J.copy()
        Jl.clear_level(l)
        cols = Cols(range(l, l + h + 1))
        rows = Rows(range(l, l + h + 1))
        Jm = jacobian(Jl, rows, cols)
        K = kernel(Jm)
        nl = Cols([l]).n
        proj = rank(K[:nl, :].copy()) if K.shape[1] else 0
        out.append(proj)
    print(f'level {l}: d_l(h), h = 0..{len(out)-1}: {out}', flush=True)
