"""Obstruction function with diagnostics.  F_N(eps; nf) = min residual of P_N (QS, free axis) with the
cos(nfp*phi) coefficient of the radial axis component (rotating frame) frozen at eps.
Prints: F, convergence indicator (ratio of residual over the last 10 iterations), p'(0), I2, iota0, etabar,
axis non-circularity, and the number of singular values of the Jacobian below 1e-9 s0 (solution-set dimension
incl. gauge).  Saves solutions to sol_<tag>_N<N>_nf<nf>.pkl."""
import sys, time, pickle, numpy as np, jax, jax.numpy as jnp
from nae import NAE, initial_guess, gn_solve, pad
nfp, eps, Nmax = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
nfs = [int(a) for a in sys.argv[4].split(',')]
maxit = int(sys.argv[5]); tag = sys.argv[6]
pp0 = float(sys.argv[7]) if len(sys.argv) > 7 else None      # freeze p'(0) at this value if given
fix = {('x', 0, (0, 1, 0)): 0, ('G', None, 0): 0}
if pp0 is not None:
    fix[('pp', None, 0)] = 0
prev = {}
for nf in nfs:
    p = None
    for N in range(2, Nmax + 1):
        prob = NAE(N, nf, qs=True, nfp=nfp, fix=fix)
        p0 = pad(p, prob) if p is not None else (pad(prev[N], prob) if N in prev else
                                                 initial_guess(prob, [1, eps], [0, -eps], etabar=-0.9))
        x0 = np.array(p0['x'][0]); x0[0, 1, 0] = eps; p0['x'][0] = jnp.array(x0)
        if pp0 is not None:
            a = np.array(p0['pp']); a[0] = pp0; p0['pp'] = jnp.array(a)
        t0 = time.time()
        p, res, hist = gn_solve(prob, p0, maxit=maxit, stag=1e-2)
        prev[N] = p
        g = prob.axis_geometry(p)
        z = prob.pack(p)
        s = np.linalg.svd(np.array(jax.jacfwd(lambda zz: prob.residual(prob.unpack(zz)))(z)), compute_uv=False)
        nul = [int(np.sum(s < t * s[0])) for t in (1e-9, 1e-6)]
        print("nfp %d eps %.3g N %d nf %2d: F %.3e (%3d its %4.0fs conv10 %.2f) kappa_var %.2e tau_max %.2e iota %.4f eta %.3f pp0 %.3e I2 %.2e null(1e-9,1e-6) %s of %d" % (
            nfp, eps, N, nf, res, len(hist) - 1, time.time() - t0, hist[-1] / hist[max(0, len(hist) - 11)],
            g['kappa_var'], g['tau_max'], float(p['iota'][0]), float(p['B'][0][0, 0]), float(p['pp'][0]),
            float(p['I'][0]), nul, len(s)), flush=True)
        pickle.dump({k: (np.array(v) if not isinstance(v, list) else [np.array(a) for a in v]) for k, v in p.items()},
                    open("swarm/P2/sol_%s_N%d_nf%d.pkl" % (tag, N, nf), "wb"))
