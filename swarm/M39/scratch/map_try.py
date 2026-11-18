import numpy as np, sys
sys.path.insert(0, 'swarm/M39/qslib/tests')
import jax, jax.numpy as jnp
jax.config.update("jax_enable_x64", True)
from qslib import acceptance as A
import qs_test_fields as F
eps = 0.3
a, b = np.sqrt(1 + eps), np.sqrt(1 - eps)
def X(q):
    psi0, alpha, zeta = q
    u = -eps / 2 + jnp.sqrt(psi0) * jnp.cos(alpha)
    v = jnp.sqrt(psi0) * jnp.sin(alpha)
    L = jnp.sqrt((1 + jnp.sqrt(1 - 4 * (u**2 + v**2))) / 2)
    c, s = jnp.cos(zeta), jnp.sin(zeta)
    return jnp.array([a * (L * c + (u * c + v * s) / L), b * (L * s + (v * c - u * s) / L), v * jnp.cos(2 * zeta) - u * jnp.sin(2 * zeta)])
fam = F.landreman1(eps)
q = jnp.array([0.02, 0.7, 1.3])
Jq = jax.jacfwd(X)(q)
Bc = fam["B"](X(q))
print("dX/dzeta", Jq[:, 2], "B", Bc, "ratio", Jq[:, 2] / Bc)
print("psi(X(q))", fam["psi"](X(q)), "q0", q[0])
