"""Local structure of the obstruction o on B_n at a seed: dim of the tangent space T of B_n (in (za, v) space),
dimension of the obstruction space (rank of the projector on coker), singular values of the derivative of o along T,
and the minimum-norm Gauss-Newton step to o = 0 (size of the step that the linear model needs).
usage: locrank.py seed.pkl [free_pp0 0/1]"""
import sys, pickle, numpy as np
sys.argv = [sys.argv[0], sys.argv[1], '0', '/dev/null'] + sys.argv[2:3]
exec(open('swarm/M3/lsred.py').read().split("vf = np.array(raw['v'])")[0])
vf = np.array(raw['v'])
za, vf, nc = project(za, vf)
Q, r, z2, Jz = Qval(za, vf)
A = Qjac(za, vf, z2, Jz)
Jc = cons_jac(za, vf)
Uc, sc, Vct = np.linalg.svd(Jc, full_matrices=True)
rk = int(np.sum(sc > 1e-10 * sc[0])); K = Vct[rk:].T
print("constraint rank %d of %d unknowns -> dim T = %d (s.v. around the cut: %s)" % (rk, Jc.shape[1], K.shape[1], " ".join("%.1e" % x for x in sc[rk - 3:rk + 2])))
# obstruction space: orthonormal basis of range(P_perp) restricted to where r lives = left null space of Jz within harmonic-2 rows
U, s, _ = np.linalg.svd(Jz, full_matrices=False)
# A K: derivative of o along T
AK = A @ K
ua, sa, va = np.linalg.svd(AK, full_matrices=False)
print("Q %.4e ; s.v. of D o|_T: %s" % (Q, " ".join("%.2e" % x for x in sa[:12])))
y = np.linalg.lstsq(AK, -r, rcond=1e-10)[0]
print("linear model: min |r + AK y| = %.2e with |y| = %.2e ; |K y| parts: za %.2e v %.2e" % (np.linalg.norm(r + AK @ y), np.linalg.norm(y), np.linalg.norm((K @ y)[:na]), np.linalg.norm((K @ y)[na:])))
# effective dimension of the obstruction space: rank of [r, AK] columns
print("rank of span{r, D o}: %d" % np.linalg.matrix_rank(np.concatenate([r[:, None], AK], 1), tol=1e-8 * np.linalg.norm(AK)))
