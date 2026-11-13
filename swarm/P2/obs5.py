"""Min residual of P_N with the axis coefficient frozen, warm-started from any saved solution (padded or
truncated to (N, nf); phi-dependent part optionally scaled by f, so the frozen amplitude is f*eps).
usage: obs5.py in.pkl nfp nf N rounds out.pkl [f] [freeze_pp0]      25 iterations per round"""
import sys, pickle, time, numpy as np, jax, jax.numpy as jnp
from nae import NAE, gn_solve, pad
fn, nfp, nf, N, rounds, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
f = float(sys.argv[7]) if len(sys.argv) > 7 else 1.0
fix = {('x', 0, (0, 1, 0)): 0, ('G', None, 0): 0}
if len(sys.argv) > 8 and sys.argv[8] == '1':
    fix[('pp', None, 0)] = 0
raw = pickle.load(open(fn, 'rb'))
if 'p' in raw: raw = raw['p']
p = {k: ([jnp.array(a) for a in v] if isinstance(v, list) else jnp.array(v)) for k, v in raw.items()}
prob = NAE(N, nf, qs=True, nfp=nfp, fix=fix)
p = pad(p, prob)
if f != 1.0:
    for k in ('x', 'beta'):
        p[k] = [a.at[:, 1:].multiply(f) for a in p[k]]
tag = "%s N%d nf%d f%.3g" % (out.split('/')[-1], N, nf, f)
for r in range(rounds):
    t0 = time.time()
    p, res, hist = gn_solve(prob, p, maxit=25)
    g = prob.axis_geometry(p)
    parts = prob.residual_parts(p)
    top = " ".join("%s%.0e" % (k, float(jnp.sqrt(jnp.mean(v[-1] ** 2)))) for k, v in parts.items())
    low = float(np.sqrt(sum(float(jnp.sum(a ** 2)) for k, v in parts.items() for a in v[:-1]) / (prob.nth * prob.nphi)))
    print("%s r%d: F %.3e -> %.3e (%d its, %.0fs) eps %.4f kvar %.3f iota %.4f eta %.3f pp0 %.3f nonax %.2f | low %.1e top %s" % (
        tag, r, hist[0], res, len(hist) - 1, time.time() - t0, float(p['x'][0][0, 1, 0]), g['kappa_var'], float(p['iota'][0]),
        float(p['B'][0][0, 0]), float(p['pp'][0]), prob.nonax(p), low, top), flush=True)
    pickle.dump({k: (np.array(v) if not isinstance(v, list) else [np.array(a) for a in v]) for k, v in p.items()}, open(out, 'wb'))
    if len(hist) < 3 or res < 1e-13:
        break
