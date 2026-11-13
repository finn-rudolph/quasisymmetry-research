import sys, numpy as np, jax, jax.numpy as jnp
from nae import NAE, initial_guess, gn_solve, pad
fix = {('B', 0): 0, ('pp', None, 0): 0, ('I', None, 0): 0, ('B', 1, (1, 0)): 0, ('B', 1, (2, 0)): 0}
if len(sys.argv) > 1: fix['iota'] = 0
p = None
for N in (2, 3):
    pr = NAE(N, 0, nfp=1, fix=fix)
    if p is None:
        p0 = initial_guess(pr, [1.0], [0.0], etabar=-0.7)
        a = np.array(p0['pp']); a[0] = 0.3; p0['pp'] = jnp.array(a)
        a = np.array(p0['I']); a[0] = 0.2; p0['I'] = jnp.array(a)
        b = np.array(p0['B'][1]); b[1, 0] = 0.15; b[2, 0] = 0.05; p0['B'][1] = jnp.array(b)
    else:
        p0 = pad(p, pr)
    p, res, hist = gn_solve(pr, p0, maxit=200, tol=1e-14, verbose=(N == 3))
    np.set_printoptions(precision=4, suppress=True, linewidth=200)
    print("N", N, "res %.1e" % res, "iota", np.array(p['iota']), "G", np.array(p['G']), "I", np.array(p['I']), "pp", np.array(p['pp']))
    print(" x0", np.array(p['x'][0]).ravel(), "x1", np.array(p['x'][1]).reshape(2, 3), "B", [np.array(b).ravel() for b in p['B']])
    print(" beta", [np.array(b).ravel() for b in p['beta']])
