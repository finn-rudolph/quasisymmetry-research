"""Is the axisymmetric base of P2's fourth-order family a bifurcation seed?
Take the j=0 part z0 of a family point (nfp 2, nf 4, P_5), polish it to an exact axisymmetric P_5 solution
(min-norm LM steps, G0 and pp0 frozen), then the mode-n linearisation (n = 2 = nfp*j, j=1):
  slope = min |J_n dz| over mode-n geometry with radial cos(n phi) axis coefficient = 1,
and the same for the family's own (j=1 part)/eps.   usage: base.py file.pkl [n]"""
import sys, pickle, numpy as np, jax, jax.numpy as jnp
sys.path.insert(0, 'swarm/P2')
from jax.flatten_util import ravel_pytree
from nae import NAE, pad, gn_solve
fn = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 2
raw = pickle.load(open(fn, 'rb'))
N = len(raw['x']) - 1
eps = float(raw['x'][0][0, 1, 0])
def axi(raw):
    q = {}
    for k, v in raw.items():
        q[k] = [jnp.array(a[:, :1]) for a in v] if isinstance(v, list) else jnp.array(v)
    return q
fix = {('G', None, 0): 0, ('pp', None, 0): 0}
pa = NAE(N, 0, nfp=1, fix=fix)
z0 = axi(raw)
print("raw base residual (axisym P_%d): %.2e" % (N, float(jnp.linalg.norm(pa.residual(z0)))))
zb, res, hist = gn_solve(pa, z0, maxit=60, tol=1e-14)
d = ravel_pytree(zb)[0] - ravel_pytree(z0)[0]
print("polished: res %.2e after %d its, |change| %.2e, iota0 %.5f etabar %.5f" % (res, len(hist) - 1, float(jnp.linalg.norm(d)), float(zb['iota'][0]), float(zb['B'][0][0, 0])))
pickle.dump({k: (np.array(v) if not isinstance(v, list) else [np.array(a) for a in v]) for k, v in zb.items()}, open(fn.split('/')[-1].replace('.pkl', '_base.pkl').replace('sol_', 'swarm/M3/'), 'wb'))

def modeJ(zb, n):
    pr = NAE(N, 1, nfp=n, qs=True)
    q = pad(zb, pr)
    zq, unr = ravel_pytree(q)
    J = np.array(jax.jacfwd(lambda z: pr.residual(unr(z)))(zq))
    lab = jax.tree_util.tree_map(lambda a: np.zeros(a.shape), pr.zeros())
    for k in ('x', 'beta'):
        for a in lab[k]:
            a[:, 1:] = 1.0
    lab['x'][0][0, 1, 0] = 2.0                 # radial cos(n phi) axis coefficient
    L = np.array(ravel_pytree(lab)[0])
    return J, np.nonzero(L == 1.0)[0], np.nonzero(L == 2.0)[0][0], pr, unr, zq
for nn in sorted(set([n, 3, 4])):
    J, geo, ia, pr, unr, zq = modeJ(zb, nn)
    A = J[:, geo]; b = J[:, ia]
    s = np.linalg.svd(np.concatenate([A, b[:, None]], 1), compute_uv=False)
    sol = np.linalg.lstsq(A, -b, rcond=1e-12)[0]
    slope = np.linalg.norm(A @ sol + b)
    print("n=%d: cols %d, smallest s.v. of [geo|axis]: %s ; slope %.3e" % (nn, len(geo) + 1, " ".join("%.1e" % v for v in s[-4:]), slope))
# the family's own first-order vector (j=1 part / eps) applied to J_n at the polished base
J, geo, ia, pr, unr, zq = modeJ(zb, n)
fam = jax.tree_util.tree_map(lambda a: np.zeros(a.shape), pr.zeros())
for k in ('x', 'beta'):
    for i, a in enumerate(raw[k]):
        fam[k][i][:, 1:3] = a[:, 1:3] / eps
v = np.array(ravel_pytree(fam)[0])
print("family vector: |J_n v|/|v| = %.3e  (|v| = %.2e, |J_n v| = %.3e)" % (np.linalg.norm(J @ v) / np.linalg.norm(v), np.linalg.norm(v), np.linalg.norm(J @ v)))
