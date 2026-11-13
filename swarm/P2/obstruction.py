"""Obstruction function: F_N(eps; nf) = min residual of P_N (QS, free axis) with one non-axisymmetric axis
Fourier coefficient frozen at eps (cos(nfp*phi) mode of the radial component in the rotating frame).
If F_N -> 0 exponentially in nf: P_N has non-axisymmetric solutions.  If F_N saturates: obstruction at order N."""
import sys, time, numpy as np, jax.numpy as jnp
from nae import NAE, initial_guess, gn_solve, pad
nfp, eps, Nmax = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
nfs = [int(a) for a in sys.argv[4].split(',')]
maxit = int(sys.argv[5]) if len(sys.argv) > 5 else 80
fix = {('x', 0, (0, 1, 0)): 0}
prev = {}
for nf in nfs:
    p = None
    for N in range(2, Nmax + 1):
        prob = NAE(N, nf, qs=True, nfp=nfp, fix=fix)
        if p is not None:
            p0 = pad(p, prob)
        elif N in prev:
            p0 = pad(prev[N], prob)
        else:
            p0 = initial_guess(prob, [1, eps], [0, -eps], etabar=-0.9)
        x0 = np.array(p0['x'][0]); x0[0, 1, 0] = eps; p0['x'][0] = jnp.array(x0)
        t0 = time.time()
        p, res, hist = gn_solve(prob, p0, maxit=maxit, stag=2e-3)
        prev[N] = p
        g = prob.axis_geometry(p)
        print("nfp %d eps %.3g N %d nf %2d: F %.3e (%3d its %4.0fs) nonax_axis %.2e kappa_var %.2e tau_max %.2e iota %.4f eta %.3f" % (
            nfp, eps, N, nf, res, len(hist) - 1, time.time() - t0, g['nonax'], g['kappa_var'], g['tau_max'],
            float(p["iota"][0]), float(p["B"][0][0, 0])), "conv10 %.3f" % (hist[-1] / hist[max(0, len(hist) - 11)]), flush=True)
