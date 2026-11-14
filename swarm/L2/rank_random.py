"""L2: rank of the Galerkin tower Jacobian at random points (exact count of equations - identities).
If the only identities are the top harmonics of Q4 (2 functions per order), then
  rank = min(nx, m - 2 N (2 nf + 1))  generically.  Extra rank loss = further identities valid for all X.
usage: rank_random.py N nf [sym]
"""
import sys
import numpy as np
import jax, jax.numpy as jnp
from tower import Tower, sym_mask

N, nf = int(sys.argv[1]), int(sys.argv[2])
sym = len(sys.argv) > 3 and sys.argv[3] == '1'
import os
tw = Tower(N, nf, extra_phi=os.environ.get("L2_NOPHI", "0") != "1")
rng = np.random.default_rng(1)
for trial in range(1):
    x = rng.normal(size=tw.nx) * 0.5
    x[tw.offs[0]:tw.offs[1]] *= 2.0
    if sym:
        x = x * sym_mask(tw)
    J = np.asarray(jax.jacfwd(tw.residual)(jnp.array(x)))
    r, groups = tw.residual(jnp.array(x), with_groups=True)
    if sym:
        m = sym_mask(tw); J = J[:, m]
    J = J[np.linalg.norm(J, axis=1) > 1e-13]
    s = np.linalg.svd(J, compute_uv=False)
    rk = int(np.sum(s > 1e-10 * s[0]))
    gap = s[rk - 1] / s[rk] if rk < len(s) else np.inf
    print(f'N={N} nf={nf} sym={sym} trial {trial}: rows {J.shape[0]}, cols {J.shape[1]}, rank {rk}, '
          f'rows-rank {J.shape[0]-rk}, cols-rank {J.shape[1]-rk}, gap {gap:.1e}, 2N(2nf+1) = {2*N*(2*nf+1)}')
