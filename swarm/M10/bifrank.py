"""Which base data control the bifurcation conditions of P_N at mode n (SS class)?  At a point of A_N^SS (an SS seed
padded to N and re-solved axisymmetrically), with v = least-squares mode-n vector (radial cos axis coefficient 1):
W = orthonormal basis of range([J_g, b, J_B]) minus range(J_g)  (dim = QS coker + 1; J_B = non-QS mode-n B_k columns),
conditions' derivative M = W^T (d/dza J_n v) K_A, K_A = T A_N^SS; ranks of M on the subspaces of T A_N^SS that fix all
base data of order <= k (k = -1: no restriction).
usage: bifrank.py sym_seed.pkl N [free_pp 0/1]"""
import sys, pickle, numpy as np, jax, jax.numpy as jnp
from jax.flatten_util import ravel_pytree
from m10tools import Bif, pad, lm
fn, N = sys.argv[1], int(sys.argv[2]); free_pp = len(sys.argv) > 3 and sys.argv[3] == '1'
raw = pickle.load(open(fn, 'rb')); No, n = raw['N'], raw['n']
bo = Bif(raw['z0'], No, n, sym=True, free_pp=free_pp)
b = Bif(raw['z0'], N, n, sym=True, free_pp=free_pp)
za, nr = lm(lambda z: np.array(b.fa(z)), lambda z: np.array(b.Ja(z)), b.za0.copy(), maxit=30, tol=1e-13, verbose=False)
pz = b.pa.unpack(jnp.array(za))
print("P_%d axisymmetric base |R| %.1e  iota0 %.4f etabar %.4f pp0 %.4f I2 %.4f" % (N, nr, float(pz['iota'][0]), float(pz['B'][0][0, 0]),
      float(pz['pp'][0]), float(pz['I'][0])), flush=True)
M1 = b.M1; zb = np.array(M1.embed(jnp.array(za)))
L = jax.tree_util.tree_map(lambda a: np.zeros(a.shape), M1.pr.zeros())
for a in L['B']: a[:, 1] = 1.0; a[:, 2] = 1.0
Bc = np.nonzero(np.array(ravel_pytree(L)[0]) > 0.5)[0]; Bc = Bc[M1.par[Bc] > 0]
J = M1.jac(zb, np.concatenate([b.g1, [b.ic1], Bc])).real
ng = len(b.g1); Jg, bcol, JB = J[:, :ng], J[:, ng], J[:, ng + 1:]
U, s, _ = np.linalg.svd(Jg, full_matrices=False); rg = int(np.sum(s > 1e-11 * s[0])); Qg = U[:, :rg]
X = np.concatenate([bcol[:, None], JB], 1); X = X - Qg @ (Qg.T @ X)
Ux, sx, _ = np.linalg.svd(X, full_matrices=False); rw = int(np.sum(sx > 1e-9 * sx[0])); W = Ux[:, :rw]
vf = -np.linalg.lstsq(Jg, bcol, rcond=1e-12)[0]
print("rank J_g %d of %d cols (dangling %d); dim W (QS coker + 1) = %d ; s.v. %s ; slope |P_W b| = %.3e" % (rg, ng, ng - rg, rw,
      " ".join("%.1e" % x for x in sx[:rw + 1]), np.linalg.norm(W.T @ bcol)), flush=True)
h = 1e-30
cols = np.concatenate([M1.pos])
Jc = M1.jac(zb + 1j * h * b.V1(vf), cols); HE = (Jc.imag / h) @ b.E1[M1.pos]
Ja = np.array(b.Ja(za)); s2, Vt = np.linalg.svd(Ja, full_matrices=False)[1:]; ra = int(np.sum(s2 > 1e-10 * s2[0])); KA = Vt[ra:].T
Mfull = W.T @ HE @ KA
ordt = jax.tree_util.tree_map(lambda a: np.zeros(a.shape), b.pa.zeros())
for j, a in enumerate(ordt['x']): a[...] = j
for j, a in enumerate(ordt['B']): a[...] = j + 1
for j, a in enumerate(ordt['beta']): a[...] = j + 1
for key, first in (('G', 0), ('I', 2), ('iota', 0), ('pp', 0)):
    ordt[key] = np.array([first + 2 * i for i in range(len(ordt[key]))], float)
mk = np.array(ravel_pytree(b.pa.mask())[0]) > 0.5
od = np.array(ravel_pytree(ordt)[0])[mk]
print("dim A_%d^SS = %d" % (N, KA.shape[1]))
for k in range(-1, N + 1):
    P = KA[od <= k]
    r = np.linalg.matrix_rank(P, 1e-9) if P.size else 0
    ker = np.linalg.svd(P, full_matrices=True)[2][r:].T if P.size else np.eye(KA.shape[1])
    Mk = Mfull @ ker
    sv = np.linalg.svd(Mk, compute_uv=False) if Mk.size else np.zeros(1)
    rk = int(np.sum(sv > 1e-8 * max(np.linalg.svd(Mfull, compute_uv=False)[0], 1e-300)))
    print("fix order <= %2d: free directions %2d ; rank of conditions %d of %d ; s.v. %s" % (k, ker.shape[1], rk, rw,
          " ".join("%.1e" % x for x in sv[:rw])), flush=True)
