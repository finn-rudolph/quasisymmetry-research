"""Mode-n linearisation at a saved axisymmetric seed: QS cokernel (real dim), kernel, slope of the axis column.
usage: cok2.py seed.pkl n [n ...]"""
import sys, pickle, numpy as np, jax, jax.numpy as jnp
from jax.flatten_util import ravel_pytree
from nae import NAE, pad
raw = pickle.load(open(sys.argv[1], 'rb'))
if 'p' in raw: raw = raw['p']
p = {k: ([jnp.array(a) for a in v] if isinstance(v, list) else jnp.array(v)) for k, v in raw.items()}
N = len(raw['x']) - 1
for n in [int(a) for a in sys.argv[2:]]:
    pr1 = NAE(N, 1, nfp=n, qs=False)
    q = pad(p, pr1)
    zq, unr = ravel_pytree(q)
    J = np.array(jax.jacfwd(lambda z: pr1.residual(unr(z)))(zq))
    lab = jax.tree_util.tree_map(lambda a: np.zeros(a.shape), pr1.zeros())
    for k in ('x', 'beta'):
        for a in lab[k]: a[:, 1:] = 1.0
    for a in lab['B']: a[:, 1:] = 2.0
    L = np.array(ravel_pytree(lab)[0]); geo, bb = np.nonzero(L == 1.0)[0], np.nonzero(L == 2.0)[0]
    ind = jax.tree_util.tree_map(lambda a: np.zeros(a.shape), pr1.zeros()); ind['x'][0][0, 1, 0] = 1.0
    j = int(np.nonzero(np.array(ravel_pytree(ind)[0]) > 0.5)[0][0])
    rk = lambda M: int(np.sum(np.linalg.svd(M, compute_uv=False) > 1e-9 * np.linalg.svd(M, compute_uv=False)[0]))
    r_qs, r_all = rk(J[:, geo]), rk(J[:, np.concatenate([geo, bb])])
    rest = np.array([i for i in geo if i != j])
    w = np.linalg.lstsq(J[:, rest], -J[:, j], rcond=1e-11)[0]
    print("N %d n %d: geometry cols %d rank %d kernel %d | QS cokernel (real) %d | axis slope %.3e |w| %.1f" % (N, n, len(geo), r_qs, len(geo) - r_qs, r_all - r_qs, np.linalg.norm(J[:, rest] @ w + J[:, j]), np.linalg.norm(w)), flush=True)
