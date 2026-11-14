"""SS bifurcation seed of P_N at another mode n from the base of an SS seed (least-squares v, LM on the bordered system).
usage: nseed.py sym_seed.pkl N n out.pkl [maxit]"""
import sys, pickle, numpy as np, jax, jax.numpy as jnp
from m10tools import Bif, lm, tree_np
raw = pickle.load(open(sys.argv[1], 'rb')); N, n, out = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
maxit = int(sys.argv[5]) if len(sys.argv) > 5 else 40
b = Bif(raw['z0'], N, n, sym=True, free_pp=True); na = b.na
zb = np.array(b.M1.embed(jnp.array(b.za0)))
J = b.M1.jac(zb, np.concatenate([b.g1, [b.ic1]])).real
vf = -np.linalg.lstsq(J[:, :-1], J[:, -1], rcond=1e-12)[0]
w = np.concatenate([b.za0, vf])
F = lambda w: b.cons(w[:na], w[na:]); Jf = lambda w: b.cons_jac(w[:na], w[na:])
print("n %d start |F| %.3e" % (n, np.linalg.norm(F(w))), flush=True)
w, nr = lm(F, Jf, w, maxit=maxit, tol=1e-12, every=10)
pz = b.pa.unpack(jnp.array(w[:na]))
print("end |F| %.3e iota0 %.4f etabar %.4f pp0 %.4f I2 %.4f |v| %.1f" % (nr, float(pz['iota'][0]), float(pz['B'][0][0, 0]), float(pz['pp'][0]),
      float(pz['I'][0]), np.linalg.norm(w[na:])), flush=True)
pickle.dump({'z0': tree_np(pz), 'v_sym': w[na:], 'N': N, 'n': n, 'F': nr}, open(out, 'wb'))
