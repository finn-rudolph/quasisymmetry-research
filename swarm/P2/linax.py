"""Linearised tower at an axisymmetric solution: which axis perturbations of toroidal mode n survive in the
kernel of the Jacobian of P_N?  Output: dim of the projection of ker J onto the axis mode-n coefficients
(6 = all, 4 = all constant-speed ones, 2 = one function, 0 = rigid)."""
import sys, numpy as np, jax, jax.numpy as jnp
from jax.flatten_util import ravel_pytree
from nae import NAE, initial_guess, gn_solve, pad, make_jac
Nmax = int(sys.argv[1]); modes = [int(a) for a in sys.argv[2].split(',')]
fix = {('B', 0): 0, ('pp', None, 0): 0, ('I', None, 0): 0, ('B', 1, (1, 0)): 0, ('B', 1, (2, 0)): 0, ('G', None, 0): 0}
p = None
for N in range(2, Nmax + 1):
    pr = NAE(N, 0, nfp=1, fix=fix)
    if p is None:
        p0 = initial_guess(pr, [1.0], [0.0], etabar=-0.7)
        a = np.array(p0['pp']); a[0] = 0.3; p0['pp'] = jnp.array(a)
        a = np.array(p0['I']); a[0] = 0.2; p0['I'] = jnp.array(a)
        b = np.array(p0['B'][1]); b[1, 0] = 0.15; b[2, 0] = 0.05; p0['B'][1] = jnp.array(b)
    else:
        p0 = pad(p, pr)
    p, res, hist = gn_solve(pr, p0, maxit=200, tol=1e-14)
    out = "N %d axisym res %.1e (%d its) iota %.4f B20 %.4f |" % (N, res, len(hist) - 1, float(p['iota'][0]), float(p['B'][1][0, 0]))
    for n in modes:
        pr1 = NAE(N, 1, nfp=n, fix={('G', None, 0): 0})
        q = pad(p, pr1)
        z = pr1.pack(q)
        J = make_jac(lambda zz: pr1.residual(pr1.unpack(zz)), len(z))(z)
        U, s, Vt = np.linalg.svd(J, full_matrices=False)
        nul = int(np.sum(s < 1e-9 * s[0]))
        ker = Vt[len(s) - nul:].T if nul > 0 else np.zeros((len(z), 0))
        if J.shape[1] > len(s):
            pass
        ind = jax.tree_util.tree_map(lambda a: np.zeros(a.shape), pr1.zeros())
        ind['x'][0][0, 1:3, :] = 1.0
        iz, _ = ravel_pytree(ind)
        sel = np.nonzero(np.array(iz)[pr1._idx] > 0.5)[0]
        sp = np.linalg.svd(ker[sel], compute_uv=False) if nul > 0 else np.array([])
        gap = s[len(s) - nul - 1] / s[0] if nul < len(s) else 0
        ind2 = jax.tree_util.tree_map(lambda a: np.zeros(a.shape), pr1.zeros())
        ind2['x'][0][0, 1, 0] = 1.0
        j = int(np.nonzero(np.array(ravel_pytree(ind2)[0])[pr1._idx] > 0.5)[0][0])
        rest = np.delete(J, j, axis=1)
        w = np.linalg.lstsq(rest, -J[:, j], rcond=1e-11)[0]
        slope = np.linalg.norm(rest @ w + J[:, j])
        out += " n=%d: null %d axis-dim %d slope %.2e |" % (n, nul, int(np.sum(sp > 1e-6)), slope)
    print(out, flush=True)
