"""Count at an axisymmetric seed: rank of the mode-n linearisation of P_N with QS (B perturbations off) and
without QS (B_k mode-n perturbations free) -> real dimension of the QS cokernel.  usage: cok.py Nmax n"""
import sys, numpy as np, jax, jax.numpy as jnp
from jax.flatten_util import ravel_pytree
from nae import NAE, initial_guess, gn_solve, pad
Nmax = int(sys.argv[1]); n = int(sys.argv[2])
fx = {('B', 0): 0, ('pp', None, 0): 0, ('I', None, 0): 0, ('B', 1, (1, 0)): 0, ('B', 1, (2, 0)): 0, ('G', None, 0): 0}
p = None
for N in range(2, Nmax + 1):
    pm = NAE(N, 0, nfp=1, fix=fx)
    if p is None:
        p0 = initial_guess(pm, [1.0], [0.0], etabar=-0.7)
        a = np.array(p0['pp']); a[0] = 0.3; p0['pp'] = jnp.array(a)
        a = np.array(p0['I']); a[0] = 0.2; p0['I'] = jnp.array(a)
        b = np.array(p0['B'][1]); b[1, 0] = 0.15; b[2, 0] = 0.05; p0['B'][1] = jnp.array(b)
    else:
        p0 = pad(p, pm)
    p, res, hist = gn_solve(pm, p0, maxit=200, tol=1e-14)
    pr1 = NAE(N, 1, nfp=n, qs=False)
    q = pad(p, pr1)
    zq, unr = ravel_pytree(q)
    J = np.array(jax.jacfwd(lambda z: pr1.residual(unr(z)))(zq))
    lab = jax.tree_util.tree_map(lambda a: np.zeros(a.shape), pr1.zeros())
    for k in ('x', 'beta'):
        for a in lab[k]:
            a[:, 1:] = 1.0                      # mode-n geometry
    for a in lab['B']:
        a[:, 1:] = 2.0                          # mode-n B
    for kk, a in enumerate(lab['x']):
        pass
    L = np.array(ravel_pytree(lab)[0])
    geo, bb = np.nonzero(L == 1.0)[0], np.nonzero(L == 2.0)[0]
    rk = lambda M: int(np.sum(np.linalg.svd(M, compute_uv=False) > 1e-9 * np.linalg.svd(M, compute_uv=False)[0]))
    r_qs, r_all = rk(J[:, geo]), rk(J[:, np.concatenate([geo, bb])])
    # cumulative by order of B: add B_1, B_2, ... columns successively
    cum = []
    off = 0
    for a in lab['B']:
        m = a[:, 1:].size; off += m
        cum.append(rk(J[:, np.concatenate([geo, bb[:off]])]) - r_qs)
    print("N %d seedres %.0e: mode-n geometry cols %d rank %d (kernel %d) | with B cols (%d): rank %d => QS cokernel (real) %d | rank gained by B_1..B_k: %s" % (N, res, len(geo), r_qs, len(geo) - r_qs, len(bb), r_all, r_all - r_qs, cum), flush=True)
