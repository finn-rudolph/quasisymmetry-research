"""Bifurcation seed of P_Nnew in the SS class from an SS seed of P_Nold (base and v zero-padded): Newton homotopy
F(w) - (1 - t) F(w0) = 0 (Euler tangent predictor, min-norm Newton corrector), F = SS bordered system.
usage: p6seed.py sym_seed.pkl Nnew out.pkl [free_pp 0/1] [maxsteps]"""
import sys, time, pickle, numpy as np, jax, jax.numpy as jnp
from jax.flatten_util import ravel_pytree
from m10tools import Bif, tree_np, pad
fn, Nn, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
free_pp = len(sys.argv) > 4 and sys.argv[4] == '1'
maxsteps = int(sys.argv[5]) if len(sys.argv) > 5 else 80
raw = pickle.load(open(fn, 'rb')); No, n = raw['N'], raw['n']
bo = Bif(raw['z0'], No, n, sym=True, free_pp=free_pp)
b = Bif(raw['z0'], Nn, n, sym=True, free_pp=free_pp)
V = np.array(ravel_pytree(pad(bo.M1.unr(jnp.array(bo.V1(raw['v_sym']))), b.M1.pr))[0])
w0 = np.concatenate([b.za0, V[b.g1]]); na = b.na
F = lambda w: b.cons(w[:na], w[na:])
Jf = lambda w: b.cons_jac(w[:na], w[na:])
r0 = F(w0)
print("P_%d -> P_%d, n %d, free_pp %s: |F(w0)| %.3e ; unknowns %d" % (No, Nn, n, free_pp, np.linalg.norm(r0), len(w0)), flush=True)


def info(w):
    pz = b.pa.unpack(jnp.array(w[:na]))
    big = max(float(np.abs(np.array(a)).max()) for a in pz['x'] + pz['B'] + pz['beta'])
    return "iota0 %.4f etabar %.4f pp0 %.4f I2 %.4f |v| %.1f max|coef| %.2f" % (float(pz['iota'][0]), float(pz['B'][0][0, 0]),
            float(pz['pp'][0]), float(pz['I'][0]), np.linalg.norm(w[na:]), big)


t0 = time.time(); t, dt, w, step = 0.0, 0.05, w0.copy(), 0
while t < 1 - 1e-12 and step < maxsteps and dt > 1e-6:
    step += 1
    J = Jf(w)
    tang = np.linalg.lstsq(J, -r0, rcond=1e-12)[0]          # d/dt [F(w) - (1-t) r0] = 0  ->  J w' = -r0
    tn = min(1.0, t + dt); wn = w + (tn - t) * tang; ok = False; ngo = None
    for it in range(12):
        g = F(wn) - (1 - tn) * r0; ng = np.linalg.norm(g)
        if ng < 1e-11 * max(1.0, np.linalg.norm(r0)): ok = True; break
        if ngo is not None and ng > 0.7 * ngo: break
        ngo = ng
        wn = wn - np.linalg.lstsq(J if it == 0 else Jf(wn), g, rcond=1e-12)[0]
    s = np.linalg.svd(J, compute_uv=False)
    if ok:
        w, t = wn, tn; dt = min(dt * 1.5, 0.25)
        print("t %.4f ok (%d its) smallest s.v. %.1e | %s (%.0fs)" % (t, it, s[-1], info(w), time.time() - t0), flush=True)
        pickle.dump({'z0': tree_np(b.pa.unpack(jnp.array(w[:na]))), 'v_sym': w[na:], 'N': Nn, 'n': n, 't': t}, open(out, 'wb'))
    else:
        dt /= 3; print("t %.4f failed (|G| %.1e), dt -> %.5f" % (tn, ng, dt), flush=True)
print("end t %.4f |F| %.2e" % (t, np.linalg.norm(F(w))))
if t >= 1 - 1e-12:
    Jc = Jf(w); s, Vt = np.linalg.svd(Jc, full_matrices=False)[1:]; rk = int(np.sum(s > 1e-10 * s[0]))
    Ja = np.array(b.Ja(w[:na])); sa = np.linalg.svd(Ja, compute_uv=False); ra = int(np.sum(sa > 1e-10 * sa[0]))
    print("dim A^SS %d, dim T B^SS %d (incl. dangling) -> codim %d ; s.v. at cut %s" % (Ja.shape[1] - ra, Jc.shape[1] - rk,
          (Ja.shape[1] - ra) - (Jc.shape[1] - rk - 1), " ".join("%.1e" % x for x in s[rk - 2:rk + 2])))
