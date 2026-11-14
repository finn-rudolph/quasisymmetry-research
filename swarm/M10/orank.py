"""Rank of D o along T B_n (SS class) at a seed and at points reached by finite steps along T B_n; dimension of the
SS QS cokernel at mode 2n (rank gained by allowing the mode-2n B_k coefficients).
usage: orank.py seed.pkl [free_pp 0/1] [nsteps] [stepsize]"""
import sys, numpy as np, jax, jax.numpy as jnp
from jax.flatten_util import ravel_pytree
_a = sys.argv[1:]
nsteps = int(_a[2]) if len(_a) > 2 else 3
ssz = float(_a[3]) if len(_a) > 3 else 0.05
sys.argv = [sys.argv[0], _a[0], '/dev/null', _a[1] if len(_a) > 1 else '0', '0', '0', '1']
src = open('swarm/M10/ohom.py').read().split("t0 = time.time()")[0]
exec(src)
# SS mode-2n B_k columns of the two-harmonic problem
L = jax.tree_util.tree_map(lambda a: np.zeros(a.shape), M2.pr.zeros())
for a in L['B']:
    a[:, 3] = 1.0; a[:, 4] = 1.0
Bc = np.nonzero(np.array(ravel_pytree(L)[0]) > 0.5)[0]; Bc = Bc[M2.par[Bc] > 0]


def local(za, vf, lab):
    o, z2, U, Jz = ob(za, vf)
    Jc = b.cons_jac(za, vf); s, Vt = np.linalg.svd(Jc, full_matrices=False)[1:]
    rk = int(np.sum(s > 1e-10 * s[0])); K = Vt[rk:].T
    _, _, Dza, Dv = parts(za, vf, z2)
    A = np.concatenate([Dza, Dv], 1) @ K; A = A - U @ (U.T @ A)
    ua, sa, va = np.linalg.svd(A, full_matrices=False)
    ra = int(np.sum(sa > 1e-9 * max(sa[0], 1e-300)))
    zb = np.array(M2.embed(jnp.array(za)))
    JB = M2.jac(zb, Bc).real
    gain = np.linalg.matrix_rank(np.concatenate([Jz, JB], 1), 1e-10 * np.linalg.norm(Jz, 2)) - np.linalg.matrix_rank(Jz, 1e-10 * np.linalg.norm(Jz, 2))
    oo = o - ua[:, :ra] @ (ua[:, :ra].T @ o)
    print("%s: |o| %.4e  dim T %d  rank D o|_T %d  s.v. %s | SS QS coker at 2n: %d | |o| outside range(D o) %.3e | %s" % (
          lab, np.linalg.norm(o), K.shape[1], ra, " ".join("%.1e" % x for x in sa[:5]), gain, np.linalg.norm(oo),
          info(np.concatenate([za, vf]))), flush=True)
    return K


K = local(za, vf, "seed")
rng = np.random.default_rng(7)
for i in range(nsteps):
    d = K @ rng.standard_normal(K.shape[1]); d *= ssz * np.linalg.norm(za) / np.linalg.norm(d[:na])
    z1, v1, nc = b.project(za + d[:na], vf + d[na:])
    if nc > 1e-10: print("projection failed |C| %.1e" % nc); continue
    local(z1, v1, "step %d (|C| %.0e)" % (i, nc))
# support of T B_n and of the o-active directions by coefficient block
lab = jax.tree_util.tree_map(lambda a: np.zeros(a.shape), b.pa.zeros()); names = []
for key in ('x', 'beta', 'B'):
    for i, a in enumerate(lab[key]):
        names.append('%s%d' % (key, i + (1 if key == 'B' else 0))); a[...] = len(names)
for key in ('G', 'I', 'iota', 'pp'):
    for j in range(len(lab[key])):
        names.append('%s%d' % (key, 2 * j + (2 if key == 'I' else 0))); lab[key][j] = len(names)
mk = np.array(ravel_pytree(b.pa.mask())[0]) > 0.5
Lb = (np.array(ravel_pytree(lab)[0])[mk] - 1).astype(int)
o, z2, U, Jz = ob(za, vf)
_, _, Dza, Dv = parts(za, vf, z2)
A = np.concatenate([Dza, Dv], 1) @ K; A = A - U @ (U.T @ A)
ua, sa, va = np.linalg.svd(A, full_matrices=False)
act = K @ va[:2].T; idle = K @ va[2:].T
def supp(Kx, lab_):
    Kz = Kx[:na]; w = np.zeros(len(names))
    for i in range(na): w[Lb[i]] += np.sum(Kz[i] ** 2)
    w /= max(w.sum(), 1e-300)
    print("%-22s (v part %.2f): " % (lab_, np.sum(Kx[na:] ** 2) / np.sum(Kx ** 2)) + " ".join("%s %.2f" % (names[i], w[i]) for i in range(len(names)) if w[i] > 5e-3))
supp(K, "T B_n (all)"); supp(act, "o-active (2)"); supp(idle, "o-idle")
for i in range(2):
    a = act[:, i]; pz = b.pa.unpack(jnp.array(a[:na]))
    print("active dir %d: d iota0 %.3f d etabar %.3f d I2 %.3f d pp0 %.3f d iota2 %.3f |d x1| %.3f |d x2| %.3f |d x3| %.3f" % (i, float(pz['iota'][0]),
          float(pz['B'][0][0, 0]), float(pz['I'][0]), float(pz['pp'][0]), float(pz['iota'][1]), np.linalg.norm(pz['x'][1]), np.linalg.norm(pz['x'][2]), np.linalg.norm(pz['x'][3])))
