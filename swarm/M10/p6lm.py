"""LM on the SS bordered system of P_N from a seed pickle (already at N, with v_sym), or padded from a lower order.
usage: p6lm.py seed.pkl N out.pkl [free_pp] [maxit]"""
import sys, pickle, numpy as np, jax, jax.numpy as jnp
from jax.flatten_util import ravel_pytree
from m10tools import Bif, lm, pad, tree_np
fn, N, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
free_pp = len(sys.argv) > 4 and sys.argv[4] == '1'; maxit = int(sys.argv[5]) if len(sys.argv) > 5 else 60
raw = pickle.load(open(fn, 'rb')); No, n = raw['N'], raw['n']
b = Bif(raw['z0'], N, n, sym=True, free_pp=free_pp)
if No == N: vf = np.array(raw['v_sym'])
else:
    bo = Bif(raw['z0'], No, n, sym=True, free_pp=free_pp)
    vf = np.array(ravel_pytree(pad(bo.M1.unr(jnp.array(bo.V1(raw['v_sym']))), b.M1.pr))[0])[b.g1]
w = np.concatenate([b.za0, vf]); na = b.na
F = lambda w: b.cons(w[:na], w[na:]); Jf = lambda w: b.cons_jac(w[:na], w[na:])
print("start |F| %.3e" % np.linalg.norm(F(w)), flush=True)
w, nr = lm(F, Jf, w, maxit=maxit, tol=1e-12, every=10)
pz = b.pa.unpack(jnp.array(w[:na]))
print("end |F| %.3e iota0 %.4f etabar %.4f pp0 %.4f I2 %.4f |v| %.1f" % (nr, float(pz['iota'][0]), float(pz['B'][0][0, 0]), float(pz['pp'][0]),
      float(pz['I'][0]), np.linalg.norm(w[na:])), flush=True)
pickle.dump({'z0': tree_np(pz), 'v_sym': w[na:], 'N': N, 'n': n, 'F': nr}, open(out, 'wb'))
