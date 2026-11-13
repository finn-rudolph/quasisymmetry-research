"""Validation of vqs_jets.py: T3 residual and diagnostics on explicit harmonic functions.
 - helical vacuum field (symmetric, |B| varies): T3 = 0, Killing defect 0;
 - helicoid field phi + z (resonant): T3 = 0;
 - generic harmonic function: T3 != 0, Killing defect != 0.
Run: swarm/sw run C7 swarm/C7/vqs_validate.py [N]
"""
import sys
import numpy as np
import jax.numpy as jnp
from vqs_jets import VQS

N = int(sys.argv[1]) if len(sys.argv) > 1 else 9
S = VQS(N)
print(f"N={N}: unknowns {S.ny}, equations {S.neq}")
x0 = jnp.array([0.9, 0.2, 0.1])


def rot_to_z(f):
    """compose f with a rigid motion so that the base point is the origin and grad f there is along e_z."""
    import jax
    g = np.asarray(jax.grad(f)(x0))
    e3 = g / np.linalg.norm(g)
    e1 = np.cross(e3, [0.3, -0.5, 0.8]); e1 /= np.linalg.norm(e1)
    e2 = np.cross(e3, e1)
    R = jnp.asarray(np.stack([e1, e2, e3], axis=1))
    return lambda x: f(x0 + R @ x)


def helical(x):
    r2 = x[0] ** 2 + x[1] ** 2
    # exact helical harmonic: Re[(x+iy)^2 e^{-2 i k z}] is not harmonic; use chi = z + phi*0.3 + harmonic in (r, phi - k z)
    # with k = 0 limit avoided: take the translation-invariant-plus-shear example chi = 0.7 z + Re (x+iy)^3 + 0.4 phi
    return 0.7 * x[2] + 0.4 * jnp.arctan2(x[1], x[0]) + 0.3 * (x[0] ** 3 - 3 * x[0] * x[1] ** 2)


def axisym(x):
    R = jnp.sqrt(x[0] ** 2 + x[1] ** 2)
    return jnp.arctan2(x[1], x[0]) + 0.5 * x[2] + 0.2 * (R**2 - 2 * x[2] ** 2) + 0.3 * jnp.log(R)


def helicoid(x):
    return jnp.arctan2(x[1], x[0]) + 0.8 * x[2]


def generic(x):
    return x[2] + 0.3 * (x[0] ** 2 - x[2] ** 2) + 0.2 * x[0] * x[1] * x[2] + 0.4 / jnp.sqrt((x[0] - 2.0) ** 2 + x[1] ** 2 + (x[2] + 1.5) ** 2)


for name, f in (("z-translation symmetric (c z + c' phi + harmonic(x,y))", helical), ("axisymmetric", axisym),
                ("helicoid phi + 0.8 z", helicoid), ("generic harmonic", generic)):
    y, _ = S.from_function(rot_to_z(f))
    r = np.asarray(S.F(y))
    lap = float(np.max(np.abs(np.asarray(S.A.d(S.A.d(S.chi(y), 0), 0) + S.A.d(S.A.d(S.chi(y), 1), 1) + S.A.d(S.A.d(S.chi(y), 2), 2)))))
    rd = S.rank_defect(y, N)
    print(f"{name}: max|T3 coeff| = {np.max(np.abs(r)):.2e}, laplace {lap:.1e}, Killing defect (K={N - 2}) = "
          f"{S.killing_defect(y, N - 2):.2e}, |gradF x gradG| rel = {rd[0]:.2e}, |G|/|F| = {rd[1]:.2e}")
