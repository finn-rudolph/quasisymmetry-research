"""QS tower with free axis: solve P_N (N = 2..Nmax) by continuation from a first-order guess; report residual,
non-axisymmetry (norm of phi-dependent coefficients in the rotating frame) and axis geometry."""
import sys, time, pickle, numpy as np, jax.numpy as jnp
from nae import NAE, initial_guess, gn_solve, pad
nfp, nf, Nmax = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
eps = float(sys.argv[4]) if len(sys.argv) > 4 else 0.045
maxit = int(sys.argv[5]) if len(sys.argv) > 5 else 60
tag = sys.argv[6] if len(sys.argv) > 6 else "t"
p = None
for N in range(2, Nmax + 1):
    prob = NAE(N, nf, qs=True, nfp=nfp)
    p0 = initial_guess(prob, [1, eps], [0, -eps], etabar=-0.9) if p is None else pad(p, prob)
    t0 = time.time()
    p, res, hist = gn_solve(prob, p0, maxit=maxit)
    g = prob.axis_geometry(p)
    print("N %d nf %d: res %.2e -> %.2e (%d its, %.0fs) nonax(axis) %.3e nonax(all) %.3e kappa_var %.3e tau_max %.3e iota %.5f etabar %.4f" % (
        N, nf, hist[0], res, len(hist) - 1, time.time() - t0, g['nonax'], prob.nonax(p), g['kappa_var'], g['tau_max'],
        float(p['iota'][0]), float(p['B'][0][0, 0])), flush=True)
    print("   hist", " ".join("%.1e" % h for h in hist[::max(1, len(hist) // 12)]), flush=True)
    pickle.dump({k: (np.array(v) if not isinstance(v, list) else [np.array(a) for a in v]) for k, v in p.items()},
                open("swarm/P2/sol_%s_N%d.pkl" % (tag, N), "wb"))
