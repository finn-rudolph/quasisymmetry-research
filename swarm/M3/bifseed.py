"""Bordered system for a bifurcation seed of P_N at toroidal mode n:
   R_axi(z0) = 0 (G0, pp0 frozen),  J_n(z0) v = 0,  v = mode-n geometry with radial cos(n phi) axis coeff = 1 and
   radial sin(n phi) axis coeff = 0.  Jacobian of the mode-n block wrt z0 by complex step.
usage: bifseed.py base.pkl N n maxit out.pkl"""
import sys, pickle, numpy as np, jax, jax.numpy as jnp
from naetools import load_axi, Modes, lm
fn, N, n, maxit, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
raw = pickle.load(open(fn, 'rb'))
vraw = raw.get('v') if ('z0' in raw and raw.get('N') == N) else None
if 'z0' in raw: raw = raw['z0']
pa, p0 = load_axi(raw, N)
za = pa.pack(p0); na = len(za)
M = Modes(pa, N, n, 1)
ic, is_ = M.axis_index(1, 0, 1), M.axis_index(1, 0, 2)
geo = np.array([i for i in M.geo(1) if i not in (ic, is_)])
# Jacobian of the embedding (index map on the free axisymmetric entries)
E = np.array(jax.jacfwd(M.embed)(jnp.array(za)))
def vfull(vf):
    return np.zeros(len(M.zq0)) + np.bincount(geo, weights=vf, minlength=len(M.zq0)) + np.eye(len(M.zq0))[ic]
fa = jax.jit(lambda z: pa.residual(pa.unpack(z)))
Ja = jax.jit(jax.jacfwd(lambda z: pa.residual(pa.unpack(z))))
def F(w):
    zq = np.array(M.embed(jnp.array(w[:na])))
    r1 = jax.jvp(M.res, (jnp.array(zq),), (jnp.array(vfull(w[na:])),))[1]
    return np.concatenate([np.array(fa(w[:na])), np.array(r1)])
def Jf(w):
    zq = np.array(M.embed(jnp.array(w[:na])))
    J, H = M.jac_cs(zq, vfull(w[na:]))
    top = np.concatenate([np.array(Ja(w[:na])), np.zeros((len(fa(w[:na])), len(geo)))], 1)
    bot = np.concatenate([H @ E, J[:, geo]], 1)
    return np.concatenate([top, bot], 0)
if vraw is None:
    J = M.jac(np.array(M.embed(jnp.array(za))))
    v0 = np.linalg.lstsq(J[:, geo], -J[:, ic], rcond=1e-12)[0]
else:
    v0 = np.array(vraw)
w = np.concatenate([np.array(za), v0])
print("start |F| %.3e" % np.linalg.norm(F(w)), flush=True)
w, nr = lm(F, Jf, w, maxit=maxit)
pz = pa.unpack(jnp.array(w[:na]))
pickle.dump({'z0': {k: (np.array(v) if not isinstance(v, list) else [np.array(a) for a in v]) for k, v in pz.items()}, 'v': np.array(w[na:]), 'N': N, 'n': n}, open(out, 'wb'))
print("final |F| %.3e |v| %.2e; G %s I %s iota %s pp %s" % (nr, np.linalg.norm(w[na:]), np.round(np.array(pz['G']), 4), np.round(np.array(pz['I']), 4), np.round(np.array(pz['iota']), 4), np.round(np.array(pz['pp']), 4)))
for i, b in enumerate(pz['B']): print("  B_%d: %s" % (i + 1, np.round(np.array(b[:, 0]), 4)))
