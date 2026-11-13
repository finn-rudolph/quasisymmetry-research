"""Continue a saved obs2.py minimisation: python resume.py <pickle> <nfp> <nf> <rounds> (25 iterations per round)."""
import sys, pickle, time, numpy as np, jax.numpy as jnp
from nae import NAE, gn_solve
fn, nfp, nf, rounds = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
raw = pickle.load(open(fn, 'rb'))
p = {k: ([jnp.array(a) for a in v] if isinstance(v, list) else jnp.array(v)) for k, v in raw.items()}
N = len(raw['x']) - 1
prob = NAE(N, nf, qs=True, nfp=nfp, fix={('x', 0, (0, 1, 0)): 0, ('G', None, 0): 0})
for r in range(rounds):
    t0 = time.time()
    p, res, hist = gn_solve(prob, p, maxit=25)
    g = prob.axis_geometry(p)
    print("%s round %d: F %.3e -> %.3e (%d its, %.0fs) kappa_var %.3f iota %.4f eta %.3f pp0 %.3f" % (
        fn.split('/')[-1], r, hist[0], res, len(hist) - 1, time.time() - t0, g['kappa_var'], float(p['iota'][0]),
        float(p['B'][0][0, 0]), float(p['pp'][0])), flush=True)
    pickle.dump({k: (np.array(v) if not isinstance(v, list) else [np.array(a) for a in v]) for k, v in p.items()}, open(fn, 'wb'))
    if len(hist) < 3:
        break
