"""L2: linear diagnostics at a tower iterate: SVD of the Jacobian, residual split into range / cokernel.
usage: diag_tower.py file.npy N nf [p2] [sym]
"""
import sys
import numpy as np
import jax, jax.numpy as jnp
from tower import Tower, report, sym_mask

fn, N, nf = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
p2 = float(sys.argv[4]) if len(sys.argv) > 4 else -0.5
sym = len(sys.argv) > 5 and sys.argv[5] == '1'
tw = Tower(N, nf, p2=p2)
x = jnp.array(np.load(fn))
r, groups = tw.residual(x, with_groups=True)
r = np.asarray(r)
J = np.asarray(jax.jacfwd(tw.residual)(x))
if sym:
    m = sym_mask(tw); J = J[:, m]
    rows = np.linalg.norm(J, axis=1) > 0
    J = J[rows]; r = r[rows]
U, s, Vt = np.linalg.svd(J, full_matrices=True)
print(f'N={N} nf={nf} sym={sym}: residuals {J.shape[0]}, unknowns {J.shape[1]}, |r| = {np.linalg.norm(r):.3e}')
print('smallest 30 singular values:', np.array2string(s[-30:], precision=2))
for tol in (1e-6, 1e-8, 1e-10):
    rk = int(np.sum(s > tol * s[0]))
    co = U[:, rk:]
    print(f'tol {tol:.0e}: rank {rk}, null dim {J.shape[1]-rk}, cokernel dim {J.shape[0]-rk}, '
          f'|r in cokernel| = {np.linalg.norm(co.T @ r):.3e}')
