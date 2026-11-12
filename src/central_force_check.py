"""Check of the Jacobian identity used for flows with spherically symmetric total pressure.

Field lines are congruent planar central-force orbits r = r(theta; psi), placed by rotations
R(psi, eta) in SO(3):  x = R(psi, eta) r(theta; psi) (cos theta, sin theta, 0).  Claim:

    det d(x)/d(psi, eta, theta) = r^2 Re{ e^{i theta} [ mu d_psi r - nu d_theta r ] },
    mu = Omega_2 + i Omega_1,  nu = W_1 - i W_2,  W = Omega x Omega',

with Omega, Omega' the body-frame angular velocities of R with respect to eta and psi.
Verified numerically (automatic differentiation) for arbitrary smooth test functions.

Run:  .venv/bin/python src/central_force_check.py
"""
import jax
import jax.numpy as jnp
import numpy as np

jax.config.update("jax_enable_x64", True)


def Rz(a):
    c, s = jnp.cos(a), jnp.sin(a)
    return jnp.array([[c, -s, 0.0], [s, c, 0.0], [0.0, 0.0, 1.0]])


def Rx(a):
    c, s = jnp.cos(a), jnp.sin(a)
    return jnp.array([[1.0, 0.0, 0.0], [0.0, c, -s], [0.0, s, c]])


def R(q):
    psi, eta = q
    return (Rz(0.7 * jnp.sin(eta) + 0.3 * psi * jnp.cos(2 * eta)) @ Rx(0.4 + 0.5 * psi + 0.2 * jnp.cos(eta + psi))
            @ Rz(eta + 0.3 * jnp.sin(eta - 2 * psi)))


def r(th, psi):
    return (1.0 + 0.3 * psi) / (1 + (0.2 + 0.1 * psi) * jnp.cos(th) + 0.05 * jnp.sin(2 * th + psi))


def x(v):
    psi, eta, th = v
    return R(jnp.array([psi, eta])) @ (r(th, psi) * jnp.array([jnp.cos(th), jnp.sin(th), 0.0]))


def vee(M):
    return jnp.array([M[2, 1], M[0, 2], M[1, 0]])


rng = np.random.default_rng(0)
worst = 0.0
for _ in range(20):
    v = jnp.asarray(rng.uniform(-1, 1, 3) * np.array([0.5, 3.0, 3.0]))
    det = jnp.linalg.det(jax.jacfwd(x)(v))
    dR = jax.jacfwd(R)(v[:2])                       # dR[..., 0] = d/dpsi, dR[..., 1] = d/deta
    Rm = R(v[:2])
    Omp, Om = vee(Rm.T @ dR[..., 0]), vee(Rm.T @ dR[..., 1])
    W = jnp.cross(Om, Omp)
    mu, nu = Om[1] + 1j * Om[0], W[0] - 1j * W[1]
    rr = r(v[2], v[0])
    claim = rr**2 * jnp.real(jnp.exp(1j * v[2]) * (mu * jax.grad(r, 1)(v[2], v[0]) - nu * jax.grad(r, 0)(v[2], v[0])))
    worst = max(worst, abs(float(det - claim)) / (abs(float(det)) + 1e-12))
print("max relative mismatch over 20 random points: %.1e" % worst)
