"""Truncate a seed file (z0, v) from P_N to P_K (K < N): the P_K equations are a subset of P_N's and involve only
P_K unknowns, so a bifurcation seed of P_N truncates to one of P_K.  usage: trunc.py in.pkl K out.pkl"""
import sys, pickle, numpy as np, jax, jax.numpy as jnp
from naetools import load_axi, Modes
sys.path.insert(0, 'swarm/P2')
from nae import pad
fn, K, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
raw = pickle.load(open(fn, 'rb')); N, n = raw['N'], raw['n']
paN, pN = load_axi(raw['z0'], N); paK, pK = load_axi(raw['z0'], K)
MN, MK = Modes(paN, N, n, 1), Modes(paK, K, n, 1)
def g1(Mx):
    ic, is_ = Mx.axis_index(1, 0, 1), Mx.axis_index(1, 0, 2)
    return np.array([i for i in Mx.geo(1) if i not in (ic, is_)]), ic
gN, icN = g1(MN); gK, icK = g1(MK)
VN = np.zeros(len(MN.zq0)); VN[gN] = raw['v']; VN[icN] = 1.0
VK = np.array(jax.flatten_util.ravel_pytree(pad(MN.unr(jnp.array(VN)), MK.pr))[0])
assert abs(VK[icK] - 1.0) < 1e-14
zK = {k: (np.array(v) if not isinstance(v, list) else [np.array(a) for a in v]) for k, v in pK.items()}
pickle.dump({'z0': zK, 'v': VK[gK], 'N': K, 'n': n}, open(out, 'wb'))
zb = np.array(MK.embed(jnp.array(paK.pack(pK))))
print("P_%d truncation: axi residual %.1e, |J_n v| %.1e" % (K, float(jnp.linalg.norm(paK.residual(pK))), np.linalg.norm(MK.jac(zb) @ VK)))
