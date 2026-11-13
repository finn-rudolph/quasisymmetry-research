import numpy as np, jax, jax.numpy as jnp
from poly_solver import Poly, lm
P = Poly(2, seed=1, qs=True, defl=0.05, isodefl=0.05); P0 = Poly(2, seed=1, qs=True)
rng = np.random.default_rng(1); n = 0
for i in range(12):
    th, f = lm(P, rng.normal(size=P.nfree) * rng.choice([0.3, 1.0]))
    if f < 1e-10:
        r0 = float(jnp.linalg.norm(P0.res(jnp.asarray(th)))); c = P.check(jnp.asarray(th))
        print(f"start {i}: deflated res {f:.1e}, plain res {r0:.1e}, ratio {f/max(r0,1e-300):.2e}, kill {c['kill']:.1e}, iso {c['iso']:.1e}")
        B0 = (P.N @ th).reshape(3, P.M); print("   nonzero coefficient count:", int(np.sum(np.abs(np.asarray(B0)) > 1e-9)), "of", B0.size)
        n += 1
        if n >= 3: break
