"""Diagnose the axisymmetric P_5 stall: which equations/orders carry the residual; try scipy trf; rank count."""
import sys, pickle, numpy as np, jax, jax.numpy as jnp
from nae import NAE, initial_guess, gn_solve, pad
fx = {('B', 0): 0, ('pp', None, 0): 0, ('I', None, 0): 0, ('B', 1, (1, 0)): 0, ('B', 1, (2, 0)): 0, ('G', None, 0): 0}
p = None
for N in range(2, 5):
    pm = NAE(N, 0, nfp=1, fix=fx)
    if p is None:
        p0 = initial_guess(pm, [1.0], [0.0], etabar=-0.7)
        a = np.array(p0['pp']); a[0] = 0.3; p0['pp'] = jnp.array(a)
        a = np.array(p0['I']); a[0] = 0.2; p0['I'] = jnp.array(a)
        b = np.array(p0['B'][1]); b[1, 0] = 0.15; b[2, 0] = 0.05; p0['B'][1] = jnp.array(b)
    else:
        p0 = pad(p, pm)
    p, res, hist = gn_solve(pm, p0, maxit=200, tol=1e-14)
for N in (5, 6):
    pm = NAE(N, 0, nfp=1, fix={('G', None, 0): 0, ('pp', None, 0): 0})
    q, res, hist = gn_solve(pm, pad(p, pm), maxit=300, tol=1e-14)
    parts = pm.residual_parts(q)
    desc = " ".join("%s:%s" % (k, ",".join("%.0e" % float(jnp.sqrt(jnp.mean(a ** 2))) for a in v)) for k, v in parts.items())
    z = pm.pack(q)
    J = np.array(jax.jacfwd(lambda zz: pm.residual(pm.unpack(zz)))(z)); s = np.linalg.svd(J, compute_uv=False)
    print("N %d gn: res %.2e its %d | %s | unknowns %d rank %d" % (N, res, len(hist) - 1, desc, len(z), int(np.sum(s > 1e-9 * s[0]))), flush=True)
    q2, res2, sol = pm.solve(pad(p, pm), max_nfev=400)
    print("N %d trf: res %.2e nfev %d" % (N, res2, sol.nfev), flush=True)
    if min(res, res2) < 1e-10:
        p = q if res < res2 else q2
        pickle.dump({k: ([np.array(a) for a in v] if isinstance(v, list) else np.array(v)) for k, v in p.items()}, open('swarm/P2/axi_N%d.pkl' % N, 'wb'))
    else:
        break
