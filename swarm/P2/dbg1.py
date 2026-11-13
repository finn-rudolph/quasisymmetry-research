import sys, numpy as np, jax.numpy as jnp
from nae import NAE, initial_guess
N = int(sys.argv[1]); nf = int(sys.argv[2])
prob = NAE(N, nf, qs=False, fix_axis=True, fix={('B', 0): 0, 'I': 0, 'pp': 0}, nfp=3)
p0 = initial_guess(prob, [1, 0.045], [0, -0.045], etabar=-0.9)
def show(p, tag):
    parts = prob.residual_parts(p)
    print(tag, {k: ["%.1e" % float(jnp.sqrt(jnp.mean(a**2))) for a in v] for k, v in parts.items()})
show(p0, "init")
p, res, sol = prob.solve(p0, max_nfev=300)
print("residual", res, "iota0", float(p['iota'][0]), "target 0.418306910215178", "G", np.array(p['G']), "nfev", sol.nfev, sol.status)
show(p, "final")
