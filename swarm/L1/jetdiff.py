import numpy as np, jax, jax.numpy as jnp
from vac import *
D = load("precise_QA"); NFP = 2
X = D["X"]; m = (D["rho"] == 0.4) | (D["rho"] == 0.6)
x = X[m][:200]
nu, dnu = make_nu()
res = {}
for tag in ("24x16_o0.18", "32x20_o0.18", "24x16_o0.12", "32x20_o0.12"):
    S = np.load(f"swarm/L1/sol_precise_QA_{tag}.npz")
    A4 = basis_jets(x, S["ys"], NFP); J0 = phi_jets(x)
    J = S["G"] * J0 + A4 @ S["c_fit"]
    res[tag] = J
    print(tag, "rms nu %.2e" % np.sqrt(np.mean(np.array(nu(jnp.array(J))) ** 2)))
a, b = res["24x16_o0.18"], res["32x20_o0.18"]
for k in range(4):
    sl = slice(OFF[k], OFF[k + 1])
    print("order", k + 1, "rel diff of jets between fits %.1e" % (np.linalg.norm(a[:, sl] - b[:, sl]) / np.linalg.norm(b[:, sl])),
          "| 0.12 vs 0.18: %.1e" % (np.linalg.norm(res["32x20_o0.12"][:, sl] - b[:, sl]) / np.linalg.norm(b[:, sl])))
# direct autodiff check of nu through the field function
S = np.load("swarm/L1/sol_precise_QA_24x16_o0.18.npz"); ims, sg = images(S["ys"], NFP)
Y = jnp.array(ims.reshape(-1, 3)); W = jnp.array((sg[:, None] * S["c_fit"][None]).ravel())
Phi = lambda p: S["G"] * jnp.arctan2(p[1], p[0]) + jnp.sum(W / jnp.linalg.norm(p[None] - Y, axis=1))
Bf = jax.grad(Phi)
F = lambda p: jnp.sum(Bf(p) ** 2); G = lambda p: jnp.dot(Bf(p), jax.grad(F)(p)); H = lambda p: jnp.dot(Bf(p), jax.grad(G)(p))
def one(p):
    a, b, c = jax.grad(F)(p), jax.grad(G)(p), jax.grad(H)(p)
    return jnp.dot(a, jnp.cross(b, c)) / (jnp.linalg.norm(a) * jnp.linalg.norm(b) * jnp.linalg.norm(c))
nd = np.array(jax.vmap(one)(jnp.array(x[:20])))
print("direct vs jets nu max diff %.1e" % np.max(np.abs(nd - np.array(nu(jnp.array(res['24x16_o0.18'][:20]))))))
print("B at x vs DESC: %.1e" % np.max(np.abs(np.array(jax.vmap(Bf)(jnp.array(x[:20]))) - D["B"][m][:20])))
