"""Check of the structure behind the sheared family of the reference paper.

Ansatz:  B_x + i B_y = exp(-i lam z) W,   B_z = (2/lam) Im[exp(-i lam z) dW/domega],
         W = i sin(K omega + c) / (2 K),  K = K(conj omega), c = c(conj omega)  (antiholomorphic).
Claims:  (i) div B = 0 for every K, c;
         (ii) J x B is a gradient  iff  Im[K (K' omega + c')] = 0, which leaves only
              K^2 = alpha wb^2 + 2 beta wb + eps,  K c' = conj(beta) wb + gamma  (gamma real).
We test curl(J x B) = 0 at random points for an allowed and a forbidden choice.

Run:  .venv/bin/python src/sheared_family_check.py
"""
import jax
import jax.numpy as jnp
import numpy as np

jax.config.update("jax_enable_x64", True)
lam, eps = 1.3, 0.8


def make_B(K, c):
    def B(x):
        w = x[0] + 1j * x[1]
        wb = jnp.conj(w)
        e = jnp.exp(-1j * lam * x[2])
        Xi = K(wb) * w + c(wb)
        h = e * 1j * jnp.sin(Xi) / (2 * K(wb))
        return jnp.array([jnp.real(h), jnp.imag(h), (2 / lam) * jnp.imag(e * 0.5j * jnp.cos(Xi))])
    return B


def curl(F):
    def c(x):
        d = jax.jacfwd(F)(x)
        return jnp.array([d[2, 1] - d[1, 2], d[0, 2] - d[2, 0], d[1, 0] - d[0, 1]])
    return c


def test(name, K, c):
    B = make_B(K, c)
    JxB = lambda x: jnp.cross(curl(B)(x), B(x))
    rng = np.random.default_rng(1)
    worst_div, worst_curl = 0.0, 0.0
    for _ in range(20):
        x = jnp.asarray([1.5 + 0.4 * rng.uniform(), 0.9 + 0.4 * rng.uniform(), 0.3 * rng.uniform()])
        worst_div = max(worst_div, abs(float(jnp.trace(jax.jacfwd(B)(x)))))
        worst_curl = max(worst_curl, float(jnp.linalg.norm(curl(JxB)(x)) / (jnp.linalg.norm(JxB(x)) + 1e-300)))
    print(f"{name:55s} max|div B| = {worst_div:.1e}   max|curl(JxB)|/|JxB| = {worst_curl:.1e}")


Ksq = lambda wb: jnp.sqrt(wb**2 + eps)
beta, gamma = 0.3 - 0.2j, 0.25
Kb = lambda wb: jnp.sqrt(wb**2 + 2 * beta * wb + eps)
test("published family: K^2 = wb^2 + eps, c const", Ksq, lambda wb: 0.4 + 0 * wb)
test("allowed: c = gamma*asinh(wb/sqrt(eps)) (multivalued)", Ksq, lambda wb: gamma * jnp.arcsinh(wb / jnp.sqrt(eps)))
test("forbidden: c = 0.3*wb", Ksq, lambda wb: 0.3 * wb)
test("forbidden: K^2 = wb^3 + eps", lambda wb: jnp.sqrt(wb**3 + eps), lambda wb: 0.4 + 0 * wb)
