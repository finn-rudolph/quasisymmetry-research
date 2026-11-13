"""Like obs5.py but compiles once (gn_solve re-jits at every call): min residual of P_N with the axis
coefficient frozen.  usage: obs6.py in.pkl nfp nf N iters out.pkl [f] [freeze_pp0] [rcond]"""
import sys, pickle, time, numpy as np, jax, jax.numpy as jnp
from nae import NAE, pad, make_jac, MUS
fn, nfp, nf, N, iters, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
f = float(sys.argv[7]) if len(sys.argv) > 7 else 1.0
fix = {('x', 0, (0, 1, 0)): 0, ('G', None, 0): 0}
if len(sys.argv) > 8 and sys.argv[8] == '1':
    fix[('pp', None, 0)] = 0
rcond = float(sys.argv[9]) if len(sys.argv) > 9 else 1e-12
raw = pickle.load(open(fn, 'rb'))
if 'p' in raw: raw = raw['p']
p = {k: ([jnp.array(a) for a in v] if isinstance(v, list) else jnp.array(v)) for k, v in raw.items()}
prob = NAE(N, nf, qs=True, nfp=nfp, fix=fix)
p = pad(p, prob)
if f != 1.0:
    for k in ('x', 'beta'):
        p[k] = [a.at[:, 1:].multiply(f) for a in p[k]]
tag = "%s N%d nf%d f%.3g" % (out.split('/')[-1], N, nf, f)
z = prob.pack(p)
fun = lambda zz: prob.residual(prob.unpack(zz))
fj = jax.jit(fun); Jf = make_jac(fun, len(z))
r = np.array(fj(z)); nr = np.linalg.norm(r); t0 = time.time(); last = nr

def report(it):
    q = prob.unpack(jnp.array(z)); g = prob.axis_geometry(q); parts = prob.residual_parts(q)
    byord = {}
    for k, v in parts.items():
        o0 = {'E1': 0, 'E2': 1, 'E3': 0, 'E4': 1, 'E5': 0}[k]
        for i, a in enumerate(v):
            byord[o0 + i] = byord.get(o0 + i, 0.0) + float(jnp.mean(a ** 2))
    print("%s it %d: F %.3e (%.0fs) eps %.4f kvar %.3f iota %.4f eta %.3f pp0 %.3f nonax %.2f | by order %s" % (
        tag, it, nr, time.time() - t0, float(q['x'][0][0, 1, 0]), g['kappa_var'], float(q['iota'][0]), float(q['B'][0][0, 0]),
        float(q['pp'][0]), prob.nonax(q), " ".join("%.0e" % np.sqrt(byord[k]) for k in sorted(byord))), flush=True)
    pickle.dump({k: (np.array(v) if not isinstance(v, list) else [np.array(a) for a in v]) for k, v in q.items()}, open(out, 'wb'))

for it in range(iters):
    J = Jf(z)
    U, s, Vt = np.linalg.svd(J, full_matrices=False)
    keep = s > rcond * s[0]; g = U.T @ r; best = None
    for mu in MUS:
        dz = -Vt.T @ np.where(keep, s * g / (s ** 2 + mu * s[0] ** 2), 0.0)
        r2 = np.array(fj(z + dz)); n2 = np.linalg.norm(r2)
        if np.isfinite(n2) and (best is None or n2 < best[0]):
            best = (n2, dz, r2, mu)
    if best is None or best[0] >= nr:
        break
    nr, z, r = best[0], z + best[1], best[2]
    if (it + 1) % 25 == 0 or nr < 1e-13:
        report(it + 1)
    if nr < 1e-13:
        break
report(-1)
