"""Round 1: symmetrise a P_N bifurcation seed of M3 (stellarator-symmetric restriction), re-solve the bordered system in
the symmetric class, and compare tangent dimensions: A_N (full / symmetric), B_n (full / symmetric).
usage: symseed.py seed.pkl out.pkl [free_pp 0/1] [maxit]"""
import sys, pickle, numpy as np, jax, jax.numpy as jnp
from m10tools import Bif, lm, tree_np
fn, out = sys.argv[1], sys.argv[2]
free_pp = len(sys.argv) > 3 and sys.argv[3] == '1'
maxit = int(sys.argv[4]) if len(sys.argv) > 4 else 40
raw = pickle.load(open(fn, 'rb')); N, n = raw['N'], raw['n']
bs = Bif(raw['z0'], N, n, sym=True, free_pp=free_pp)
bf = Bif(raw['z0'], N, n, sym=False, free_pp=free_pp)
# M3's v -> full mode-n vector (M3: g1 = all geo(1) minus radial cos/sin axis coefficient)
V = np.zeros(len(bf.M1.zq0)); V[bf.g1] = raw['v']; V[bf.ic1] = 1.0
print("seed: |C| full %.1e" % np.linalg.norm(bf.cons(bf.za0, raw['v'])))
print("odd part of v: %.2e of %.2e" % (np.linalg.norm(V[bf.M1.par < 0]), np.linalg.norm(V)))
w = np.concatenate([bs.za0, V[bs.g1]])
F = lambda w: bs.cons(w[:bs.na], w[bs.na:])
Jf = lambda w: bs.cons_jac(w[:bs.na], w[bs.na:])
print("symmetrised start |F| %.3e" % np.linalg.norm(F(w)), flush=True)
w, nr = lm(F, Jf, w, maxit=maxit, tol=1e-13)
za, vf = w[:bs.na], w[bs.na:]
pz = bs.pa.unpack(jnp.array(za))
print("symmetric seed |F| %.2e |v| %.1f iota0 %.4f etabar %.4f pp0 %.4f I2 %.4f" % (nr, np.linalg.norm(vf), float(pz['iota'][0]),
      float(pz['B'][0][0, 0]), float(pz['pp'][0]), float(pz['I'][0])), flush=True)
pickle.dump({'z0': tree_np(pz), 'v_sym': vf, 'N': N, 'n': n, 'sym': True}, open(out, 'wb'))


def kdim(J, lab, tol=1e-10):
    s = np.linalg.svd(J, compute_uv=False)
    rk = int(np.sum(s > tol * s[0])); k = J.shape[1] - rk
    print("%-28s %4d x %4d  rank %4d  kernel %3d   s.v. at cut: %s" % (lab, J.shape[0], J.shape[1], rk, k,
          " ".join("%.1e" % x for x in s[max(rk - 3, 0):rk + 2])), flush=True)
    return k


kAs = kdim(np.array(bs.Ja(za)), "A_N symmetric")
kBs = kdim(bs.cons_jac(za, vf), "bordered symmetric")
# the same point in the full (non-symmetric) parametrisation
zaf = np.array(bf.pa.pack(pz))
Vs = bs.V1(vf); vff = Vs[bf.g1]
print("full parametrisation: |C| %.1e" % np.linalg.norm(bf.cons(zaf, vff)))
kAf = kdim(np.array(bf.Ja(zaf)), "A_N full")
kBf = kdim(bf.cons_jac(zaf, vff), "bordered full")
print("dim A sym %d, odd %d, full %d" % (kAs, kAf - kAs, kAf))
print("codim B_n: symmetric %d (kernel minus 1 dangling), full %d (kernel minus 2 dangling)" % (kAs - (kBs - 1), kAf - (kBf - 2)))
