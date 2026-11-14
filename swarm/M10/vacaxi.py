"""Vacuum constraints in P2's tower (I = 0, p' = 0, G_k = 0 for k >= 1, beta = 0; G_0 frozen as scale): axisymmetric
P_N^vac from an SS seed with these entries zeroed. Expect iota0 -> 0 (sigma equation with I_2 = 0, circular axis).
usage: vacaxi.py sym_seed.pkl N"""
import sys, pickle, numpy as np, jax, jax.numpy as jnp
from m10tools import SymNAE, pad, symmetrize, lm
raw = pickle.load(open(sys.argv[1], 'rb')); N = int(sys.argv[2])
fix = {('G', None, 0): 0, 'I': 0, 'pp': 0}
for j in range(1, (N + 1) // 2 + 1): fix[('G', None, j)] = 0
for i in range(N): fix[('beta', i)] = 0
pa = SymNAE(N, 0, nfp=1, fix=fix)
p = {k: ([jnp.array(np.array(a)[:, :1]) for a in v] if isinstance(v, list) else jnp.array(v)) for k, v in raw['z0'].items()}
p = symmetrize(pad(p, pa), pa)
p['I'] = p['I'] * 0; p['pp'] = p['pp'] * 0; p['G'] = p['G'].at[1:].set(0.0); p['beta'] = [b * 0 for b in p['beta']]
z = np.array(pa.pack(p))
f = jax.jit(lambda z: pa.residual(pa.unpack(z))); J = jax.jit(jax.jacfwd(lambda z: pa.residual(pa.unpack(z))))
print("start |R| %.2e iota0 %.4f etabar %.4f" % (np.linalg.norm(f(z)), float(p['iota'][0]), float(p['B'][0][0, 0])))
z, nr = lm(lambda z: np.array(f(z)), lambda z: np.array(J(z)), z, maxit=60, tol=1e-13, verbose=False)
q = pa.unpack(jnp.array(z)); s = np.linalg.svd(np.array(J(z)), compute_uv=False)
print("P_%d^vac axisymmetric: |R| %.2e iota0 %.2e iota2 %.3f etabar %.4f B20 %.3f | dim T %d (s.v. %s)" % (N, nr, float(q['iota'][0]),
      float(q['iota'][1]) if len(q['iota']) > 1 else 0, float(q['B'][0][0, 0]), float(q['B'][1][0, 0]), int(np.sum(s < 1e-10 * s[0])) + len(z) - len(s),
      " ".join("%.1e" % x for x in s[-4:])))
