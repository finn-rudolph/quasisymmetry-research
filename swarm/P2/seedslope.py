"""Linear obstruction slope at the axisymmetric seed nearest to a saved non-axisymmetric P_N near-solution."""
import sys, pickle, numpy as np, jax, jax.numpy as jnp
from jax.flatten_util import ravel_pytree
from nae import NAE, gn_solve, pad, make_jac
fn, n = sys.argv[1], int(sys.argv[2])
raw = pickle.load(open(fn, 'rb'))
N = len(raw['x']) - 1
p = {k: ([jnp.array(a) for a in v] if isinstance(v, list) else jnp.array(v)) for k, v in raw.items()}
pr = NAE(N, 0, nfp=1, fix={('G', None, 0): 0})
p0 = pad(p, pr)
p0, res, hist = gn_solve(pr, p0, maxit=200, tol=1e-14)
def slope_at(p0, n):
    pr1 = NAE(N, 1, nfp=n, fix={('G', None, 0): 0})
    q = pad(p0, pr1); z = pr1.pack(q)
    J = make_jac(lambda zz: pr1.residual(pr1.unpack(zz)), len(z))(z)
    ind = jax.tree_util.tree_map(lambda a: np.zeros(a.shape), pr1.zeros()); ind['x'][0][0, 1, 0] = 1.0
    j = int(np.nonzero(np.array(ravel_pytree(ind)[0])[pr1._idx] > 0.5)[0][0])
    rest = np.delete(J, j, axis=1)
    w = np.linalg.lstsq(rest, -J[:, j], rcond=1e-11)[0]
    return np.linalg.norm(rest @ w + J[:, j])
np.set_printoptions(precision=3, suppress=True, linewidth=200)
print("seed from", fn, "axisym res %.1e (%d its)" % (res, len(hist) - 1), "iota", np.array(p0['iota']), "pp", np.array(p0['pp']), "I", np.array(p0['I']))
print(" B1", np.array(p0['B'][0]).ravel(), "B2", np.array(p0['B'][1]).ravel(), "B3", np.array(p0['B'][2]).ravel() if N >= 3 else "")
print(" slopes n=%d: %.3e   n=%d: %.3e" % (n, slope_at(p0, n), n + 1, slope_at(p0, n + 1)))
