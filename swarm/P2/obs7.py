"""Min residual of P_N with the axis coefficient frozen, scipy trust-region least squares (x_scale='jac'),
chunked forward-mode Jacobian, compiled once; segments of `seg` function evaluations with pickling.
usage: obs7.py in.pkl nfp nf N segments out.pkl [f] [freeze_pp0] [seg]"""
import sys, pickle, time, numpy as np, jax, jax.numpy as jnp
from scipy.optimize import least_squares
from nae import NAE, pad, make_jac
fn, nfp, nf, N, segs, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
f = float(sys.argv[7]) if len(sys.argv) > 7 else 1.0
fix = {('x', 0, (0, 1, 0)): 0, ('G', None, 0): 0}
if len(sys.argv) > 8 and sys.argv[8] == '1':
    fix[('pp', None, 0)] = 0
seg = int(sys.argv[9]) if len(sys.argv) > 9 else 40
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
t0 = time.time(); tot = 0
for sgi in range(segs):
    sol = least_squares(lambda zz: np.array(fj(zz)), z, jac=Jf, method='trf', x_scale='jac', xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=seg)
    z = sol.x; nr = float(np.linalg.norm(sol.fun)); tot += sol.nfev
    q = prob.unpack(jnp.array(z)); g = prob.axis_geometry(q); parts = prob.residual_parts(q)
    byord = {}
    for k, v in parts.items():
        o0 = {'E1': 0, 'E2': 1, 'E3': 0, 'E4': 1, 'E5': 0}[k]
        for i, a in enumerate(v):
            byord[o0 + i] = byord.get(o0 + i, 0.0) + float(jnp.mean(a ** 2))
    print("%s nfev %d: F %.3e (%.0fs) eps %.4f kvar %.3f iota %.4f eta %.3f pp0 %.3f nonax %.2f | by order %s" % (
        tag, tot, nr, time.time() - t0, float(q['x'][0][0, 1, 0]), g['kappa_var'], float(q['iota'][0]), float(q['B'][0][0, 0]),
        float(q['pp'][0]), prob.nonax(q), " ".join("%.0e" % np.sqrt(byord[k]) for k in sorted(byord))), flush=True)
    pickle.dump({k: (np.array(v) if not isinstance(v, list) else [np.array(a) for a in v]) for k, v in q.items()}, open(out, 'wb'))
    if sol.status in (1, 2, 3, 4) or nr < 1e-13:
        print("stopped: status %d (%s)" % (sol.status, sol.message)); break
