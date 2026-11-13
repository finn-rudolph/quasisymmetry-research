"""Support of the structural (dangling) kernel of the mode-n linearisation at an axisymmetric seed, by order;
and smallest non-structural singular value divided by the largest, for several n.  usage: kerdang.py seed.pkl n..."""
import sys, pickle, numpy as np, jax, jax.numpy as jnp
from jax.flatten_util import ravel_pytree
from nae import NAE, pad
raw = pickle.load(open(sys.argv[1], 'rb'))
if 'p' in raw: raw = raw['p']
p = {k: ([jnp.array(a) for a in v] if isinstance(v, list) else jnp.array(v)) for k, v in raw.items()}
N = len(raw['x']) - 1
for n in [int(a) for a in sys.argv[2:]]:
    pr1 = NAE(N, 1, nfp=n, qs=False)
    q = pad(p, pr1); zq, unr = ravel_pytree(q)
    J = np.array(jax.jacfwd(lambda z: pr1.residual(unr(z)))(zq))
    lab = jax.tree_util.tree_map(lambda a: np.zeros(a.shape), pr1.zeros())
    for i, a in enumerate(lab['x']): a[:, 1:] = 10 + i
    for i, a in enumerate(lab['beta']): a[:, 1:] = 20 + i
    L = np.array(ravel_pytree(lab)[0]); geo = np.nonzero(L >= 10)[0]
    U, s, Vt = np.linalg.svd(J[:, geo], full_matrices=False)
    ns = int(np.sum(s < 1e-10 * s[0])); K = Vt[len(s) - ns:]
    sup = {int(c): float(np.linalg.norm(K[:, L[geo] == c])) for c in np.unique(L[geo])}
    print("N %d n %d: structural kernel %d; support by block (10+k = x_k, 20+k = beta_k): %s ; smallest non-structural sv %.2e, largest %.2e" % (
        N, n, ns, " ".join("%d:%.1e" % (c, v) for c, v in sup.items()), s[len(s) - ns - 1], s[0]), flush=True)
