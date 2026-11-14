"""Does o depend on B_n only through low-order base data?  For k = 1..5: rank of the projection of T B_n onto the base
coefficients of order <= k (x_j, B_j: j; beta_j: j+1; flux coefficients F_2i: 2i), and |D o| on the kernel of that
projection (relative to |D o|).  usage: odep.py seed.pkl [free_pp 0/1]"""
import sys, numpy as np, jax, jax.numpy as jnp
from jax.flatten_util import ravel_pytree
_a = sys.argv[1:]
sys.argv = [sys.argv[0], _a[0], '/dev/null', _a[1] if len(_a) > 1 else '0', '0', '0', '1']
exec(open('swarm/M10/ohom.py').read().split("t0 = time.time()")[0])
za, vf, nc = b.project(za, vf)
o, z2, U, Jz = ob(za, vf)
Jc = b.cons_jac(za, vf); s, Vt = np.linalg.svd(Jc, full_matrices=False)[1:]
rk = int(np.sum(s > 1e-10 * s[0])); K = Vt[rk:].T
_, _, Dza, Dv = parts(za, vf, z2)
A = np.concatenate([Dza, Dv], 1) @ K; A = A - U @ (U.T @ A)
nA = np.linalg.norm(A, 2)
ordt = jax.tree_util.tree_map(lambda a: np.zeros(a.shape), b.pa.zeros())
for j, a in enumerate(ordt['x']): a[...] = j
for j, a in enumerate(ordt['B']): a[...] = j + 1
for j, a in enumerate(ordt['beta']): a[...] = j + 1
for key, first in (('G', 0), ('I', 2), ('iota', 0), ('pp', 0)):
    ordt[key] = np.array([first + 2 * i for i in range(len(ordt[key]))], float)
mk = np.array(ravel_pytree(b.pa.mask())[0]) > 0.5
od = np.array(ravel_pytree(ordt)[0])[mk]
print("dim T B_n %d, rank D o|_T %d (|D o| %.2e); free base entries per order: %s" % (K.shape[1], np.linalg.matrix_rank(A, 1e-9 * nA), nA,
      " ".join("%d:%d" % (k, np.sum(od == k)) for k in range(7))))
for k in range(0, 7):
    P = K[:na][od <= k]
    r = np.linalg.matrix_rank(P, 1e-9 * max(np.linalg.norm(P), 1e-300)) if P.size else 0
    ker = np.linalg.svd(P, full_matrices=True)[2][r:].T if P.size else np.eye(K.shape[1])
    dk = np.linalg.norm(A @ ker, 2) / nA if ker.shape[1] else 0.0
    print("order <= %d: rank of T B_n projected %d ; kernel %d ; |D o on kernel| / |D o| = %.1e ; rank D o on kernel %d" % (k, r, ker.shape[1], dk,
          np.linalg.matrix_rank(A @ ker, 1e-9 * nA) if ker.shape[1] else 0), flush=True)
