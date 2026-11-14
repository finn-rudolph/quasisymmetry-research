"""Is the codim 9 of B_n (P_5) a property of the symmetric locus?  From a symmetric seed (full parametrisation), step
along random odd tangent directions of B_n by s, project back onto B_n (full Newton), and measure dim T B_n there.
usage: asymstep.py sym_seed.pkl [free_pp 0/1]"""
import sys, pickle, numpy as np, jax, jax.numpy as jnp
from m10tools import Bif
raw = pickle.load(open(sys.argv[1], 'rb')); N, n = raw['N'], raw['n']
free_pp = len(sys.argv) > 2 and sys.argv[2] == '1'
bs = Bif(raw['z0'], N, n, sym=True, free_pp=free_pp)
bf = Bif(raw['z0'], N, n, sym=False, free_pp=free_pp)
pz = bs.pa.unpack(jnp.array(bs.za0))
za = np.array(bf.pa.pack(pz)); vf = bs.V1(raw['v_sym'])[bf.g1]
print("start |C| %.1e" % np.linalg.norm(bf.cons(za, vf)))
par = np.concatenate([np.array(jax.flatten_util.ravel_pytree(bf.pa.zeros())[0]) * 0 + 1, np.ones(bf.nv)])
# parity of the free entries: za via the pytree, v via M1.par
from m10tools import parity_flat
pfull = parity_flat(bf.pa); zfull, _ = jax.flatten_util.ravel_pytree(bf.pa.zeros())
mk = np.array(jax.flatten_util.ravel_pytree(bf.pa.mask())[0]) > 0.5
par = np.concatenate([pfull[mk], bf.M1.par[bf.g1]])
def tdim(za, vf, tol=1e-10):
    Jc = bf.cons_jac(za, vf); s, Vt = np.linalg.svd(Jc, full_matrices=False)[1:]
    rk = int(np.sum(s > tol * s[0])); return Jc.shape[1] - rk, s[rk - 2:rk + 2], Vt[rk:].T
k, sv, K = tdim(za, vf)
odd = K[par < 0]; ev = K[par > 0]
# odd tangent directions: kernel vectors with zero even part
Ko = K @ np.linalg.svd(ev, full_matrices=True)[2][np.linalg.matrix_rank(ev, 1e-9):].T
print("dim T %d (s.v. at cut %s); odd tangent directions %d" % (k, " ".join("%.1e" % x for x in sv), Ko.shape[1]), flush=True)
rng = np.random.default_rng(1)
for s in (0.03, 0.1, 0.3):
    for trial in range(2):
        d = Ko @ rng.standard_normal(Ko.shape[1]); d *= s * np.linalg.norm(za) / np.linalg.norm(d[:bf.na])
        z1, v1, nc = bf.project(za + d[:bf.na], vf + d[bf.na:], tol=1e-12, maxit=20)
        k1, sv1, _ = tdim(z1, v1)
        pz1 = bf.pa.unpack(jnp.array(z1))
        oddsz = np.linalg.norm(z1[par[:bf.na] < 0])
        dinv = max(float(np.abs(np.array(pz1[k]) - np.array(pz[k])).max()) for k in ('G', 'I', 'iota', 'pp'))
        b1 = np.hypot(float(pz1['B'][0][0, 0]), float(pz1['B'][0][1, 0])); b10 = abs(float(pz['B'][0][0, 0]))
        print("   max change of flux functions (G,I,iota,pp) %.1e ; |B_1| change %.1e" % (dinv, abs(b1 - b10)))
        print("step %.2f trial %d: |C| %.1e  dim T %d  s.v. at cut %s | odd part of za %.2e | iota0 %.4f etabar %.4f B1s %.2e B2s %.2e B3s %.2e" % (
            s, trial, nc, k1, " ".join("%.1e" % x for x in sv1), oddsz, float(pz1['iota'][0]), float(pz1['B'][0][0, 0]),
            float(pz1['B'][0][1, 0]), float(pz1['B'][1][2, 0]), float(pz1['B'][2][2, 0])), flush=True)
