import numpy as np, jax, jax.numpy as jnp
from poly_solver import Poly, lm
P = Poly(2, seed=1, qs=True, defl=0.05, isodefl=0.05)
rng = np.random.default_rng(1)
for i in range(12):
    th, f = lm(P, rng.normal(size=P.nfree) * rng.choice([0.3, 1.0]))
    if f < 1e-10: break
th = jnp.asarray(th)
def rows(x):
    Bf = lambda y: P.B(th, y); d = jax.jacfwd(Bf)(x); b = Bf(x)
    cols = [d @ e for e in jnp.eye(3)] + [d @ jnp.cross(e, x) - jnp.cross(e, b) for e in jnp.eye(3)]
    return jnp.stack(cols, axis=1)
A = np.asarray(jax.vmap(rows)(P.kpts).reshape(-1, 6)); print("col norms", np.linalg.norm(A, axis=0))
An = A / (np.linalg.norm(A, axis=0, keepdims=True) + 1e-300)
print("sv(A)", np.linalg.svd(A, compute_uv=False)); print("eig normalized Gram", np.linalg.eigvalsh(An.T @ An))
print("jnp eigvalsh", np.asarray(jnp.linalg.eigvalsh(jnp.asarray(An.T @ An))))
