"""Checks of vac.py: boundary evaluation vs DESC points at rho=1, analytic charge jets vs autodiff, harmonicity."""
import numpy as np, jax, jax.numpy as jnp
from vac import *
D = load("precise_QA")
m = D["rho"] == 1.0
(R,), (Z,) = fourier_surface(D, D["theta"][m], D["zeta"][m])
X = D["X"][m]
print("boundary: max |R - R_desc| %.1e, |Z - Z_desc| %.1e, |phi - zeta| %.1e" % (
    np.max(np.abs(R - np.hypot(X[:, 0], X[:, 1]))), np.max(np.abs(Z - X[:, 2])),
    np.max(np.abs(np.arctan2(X[:, 1], X[:, 0]) - D["zeta"][m]))))
x = np.array([[1.0, 0.2, 0.1], [0.9, -0.3, 0.05]]); y = np.array([[1.5, 0.1, -0.3]])
J = charge_jets(x, y)[:, 0]
f = lambda p: 1 / jnp.linalg.norm(p - jnp.array(y[0]))
ds = [jax.jacfwd(f)]
for _ in range(3): ds.append(jax.jacfwd(ds[-1]))
err = 0
for k in range(4):
    T = np.array(jax.vmap(ds[k])(jnp.array(x)))
    for c, idx in enumerate(UIDX[k]):
        err = max(err, np.max(np.abs(T[(slice(None),) + idx] - J[:, OFF[k] + c])))
print("charge jets vs autodiff: %.1e" % err)
T1, T2, T3, T4 = full_tensors(jnp.array(J[0]))
print("traces (harmonic): %.1e %.1e %.1e" % (jnp.trace(T2), jnp.max(jnp.abs(jnp.einsum('iik->k', T3))), jnp.max(jnp.abs(jnp.einsum('iikl->kl', T4)))))
pj = phi_jets(x)
T1, T2, T3, T4 = full_tensors(jnp.array(pj[0]))
print("phi traces: %.1e %.1e %.1e" % (jnp.trace(T2), jnp.max(jnp.abs(jnp.einsum('iik->k', T3))), jnp.max(jnp.abs(jnp.einsum('iikl->kl', T4)))))
