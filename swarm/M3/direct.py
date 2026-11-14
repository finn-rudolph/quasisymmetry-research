"""Direct check of the second-order formula on P2's residual (NAE with nfp = n, nf = 4, default grid):
|R(z0 + eps V + eps^2 Z2)| / eps^2 -> Q as eps -> 0, with Z2 the least-squares second-order correction.
usage: direct.py seed.pkl"""
import sys, pickle, numpy as np, jax, jax.numpy as jnp
from naetools import load_axi, Modes
sys.path.insert(0, 'swarm/P2')
from nae import NAE
fn = sys.argv[1]
raw = pickle.load(open(fn, 'rb')); N, n = raw['N'], raw['n']
pa, p0 = load_axi(raw['z0'], N)
za = np.array(pa.pack(p0)); na = len(za)
M1, M = Modes(pa, N, n, 1), Modes(pa, N, n, 2)
ic1, is1 = M1.axis_index(1, 0, 1), M1.axis_index(1, 0, 2)
g1 = np.array([i for i in M1.geo(1) if i not in (ic1, is1)])
V1 = np.zeros(len(M1.zq0)); V1[g1] = raw['v']; V1[ic1] = 1.0
V = np.zeros(len(M.zq0))
for part in (1, 2): V[M.geo(1, part)] = V1[M1.geo(1, part)]
zb = np.array(M.embed(jnp.array(za)))
E = np.array(jax.jacfwd(M.embed)(jnp.array(za))); geo2 = M.geo(2)
J = M.jac(zb)
q = np.array(M.hess_vv(zb, V)) / 2
Jz = np.concatenate([J @ E, J[:, geo2]], 1)
z2 = -np.linalg.lstsq(Jz, q, rcond=1e-11)[0]
Q = np.linalg.norm(q + Jz @ z2)
Z2 = E @ z2[:na]; Z2[geo2] += z2[na:]
# embed into P2's problem with nfp = n, nf = 4 (harmonics 0..4 of n)
big = NAE(N, 4, nfp=n, qs=True)
pm = M.unr(jnp.array(zb)); pV = M.unr(jnp.array(V)); pZ = M.unr(jnp.array(Z2))
def emb4(p):
    out = big.zeros()
    for k in out:
        if isinstance(out[k], list):
            out[k] = [b.at[:, :a.shape[1]].set(a) for a, b in zip(p[k], out[k])]
        else:
            out[k] = jnp.array(p[k])
    return out
B0, BV, BZ = emb4(pm), emb4(pV), emb4(pZ)
for k in ('G', 'I', 'iota', 'pp'):
    BV[k] = jnp.zeros_like(BV[k])
print("Q (perturbative) = %.5f" % Q)
for eps in (1e-3, 1e-4, 3e-5, 1e-5, 3e-6, 1e-6):
    p = jax.tree_util.tree_map(lambda a, b, c: a + eps * b + eps ** 2 * c, B0, BV, BZ)
    r = float(jnp.linalg.norm(big.residual(p)))
    print("eps %.0e: |R| %.4e  |R|/eps^2 %.5f" % (eps, r, r / eps ** 2))
