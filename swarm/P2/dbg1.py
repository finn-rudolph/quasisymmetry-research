import sys, numpy as np, jax.numpy as jnp
from nae import NAE, initial_guess, gn_solve
N = int(sys.argv[1]); nf = int(sys.argv[2])
fix = {('B', 0): 0, 'I': 0, 'pp': 0}
if N == 1: fix['iota'] = 0
prob = NAE(N, nf, qs=False, fix_axis=True, fix=fix, nfp=3)
p0 = initial_guess(prob, [1, 0.045], [0, -0.045], etabar=-0.9)
def show(p, tag):
    parts = prob.residual_parts(p)
    print(tag, {k: ["%.1e" % float(jnp.sqrt(jnp.mean(a**2))) for a in v] for k, v in parts.items()})
p, res, hist = gn_solve(prob, p0, maxit=40)
print("N", N, "nf", nf, "residual %.3e" % res, "its", len(hist), "iota0", float(p['iota'][0]), "target 0.418306910215178")
show(p, "final")
