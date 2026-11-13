import sys, numpy as np, jax.numpy as jnp
from poly_solver import Poly, lm
d = int(sys.argv[1]); mode = sys.argv[2]; nst = int(sys.argv[3])
P = Poly(d, qs=(mode == "qs")); rng = np.random.default_rng(5)
fs = []
for i in range(nst):
    th, f = lm(P, rng.normal(size=P.nfree) * 0.5, maxit=400); fs.append(f)
print(mode, "final residuals:", " ".join(f"{f:.1e}" for f in sorted(fs)))
