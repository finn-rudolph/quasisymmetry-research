"""Pointwise MHD-equilibrium and quasisymmetry diagnostics for analytic fields.

A field is a JAX function B(x): R^3 -> R^3 (Cartesian). All derivatives are
taken by automatic differentiation in float64, so residuals of exact solutions
come out at round-off level.

Quasisymmetry (QS) tests used here, for an equilibrium J x B = grad p(psi):
  two-term   : (B x grad psi).grad|B| = F(psi) B.grad|B|
  triple     : grad psi x grad|B| . grad(B.grad|B|) = 0
  current    : J.B = a(psi) + b(psi) |B|^2        (equivalent, see report)
"""
import jax
import jax.numpy as jnp

jax.config.update("jax_enable_x64", True)


def make_diag(Bfun, psifun):
    """Return a jitted, vmapped function x[N,3] -> dict of pointwise quantities."""

    def modB(x):
        return jnp.linalg.norm(Bfun(x))

    def BdotgradB(x):
        return jnp.dot(Bfun(x), jax.grad(modB)(x))

    def one(x):
        B = Bfun(x)
        dB = jax.jacfwd(Bfun)(x)  # dB[i,j] = d_j B_i
        div = jnp.trace(dB)
        J = jnp.array([dB[2, 1] - dB[1, 2], dB[0, 2] - dB[2, 0], dB[1, 0] - dB[0, 1]])
        gpsi = jax.grad(psifun)(x)
        gB = jax.grad(modB)(x)
        gBB = jax.grad(BdotgradB)(x)
        b2 = jnp.dot(B, B)
        JxB = jnp.cross(J, B)
        return dict(
            B=B, J=J, div=div, JxB=JxB, gpsi=gpsi, modB=jnp.sqrt(b2),
            Bgpsi=jnp.dot(B, gpsi),
            JdotB=jnp.dot(J, B),
            BgB=jnp.dot(B, gB),                      # B.grad|B|
            BxpsigB=jnp.dot(jnp.cross(B, gpsi), gB),  # (B x grad psi).grad|B|
            triple=jnp.dot(jnp.cross(gpsi, gB), gBB),
            triple_scale=jnp.linalg.norm(gpsi) * jnp.linalg.norm(gB) * jnp.linalg.norm(gBB),
            JgB=jnp.dot(J, gB),
        )

    return jax.jit(jax.vmap(one))


def force_residual(d, dpdpsi):
    """max |J x B - p'(psi) grad psi| / max |J x B| over the sample."""
    r = d["JxB"] - dpdpsi * d["gpsi"]
    return float(jnp.max(jnp.linalg.norm(r, axis=1)) / jnp.max(jnp.linalg.norm(d["JxB"], axis=1)))


def qs_surface_metrics(d):
    """QS residuals on ONE flux surface (all points share psi). 0 means exact QS.

    two_term: best constant F in (B x grad psi).grad B = F B.grad B, relative residual.
    current : best (a, b) in J.B = a + b B^2, residual relative to the rms of J.B.
    triple  : rms of the scale-free triple product.
    """
    y, x = d["BxpsigB"], d["BgB"]
    F = jnp.dot(x, y) / jnp.dot(x, x)
    two = jnp.linalg.norm(y - F * x) / (jnp.linalg.norm(y) + 1e-300)
    A = jnp.stack([jnp.ones_like(d["modB"]), d["modB"] ** 2], axis=1)
    coef, *_ = jnp.linalg.lstsq(A, d["JdotB"])
    res = d["JdotB"] - A @ coef
    var = d["JdotB"] - jnp.mean(d["JdotB"])
    cur = jnp.linalg.norm(res) / (jnp.linalg.norm(d["JdotB"]) + 1e-300)
    tri = jnp.sqrt(jnp.mean((d["triple"] / d["triple_scale"]) ** 2))
    Bvar = (jnp.max(d["modB"]) - jnp.min(d["modB"])) / jnp.mean(d["modB"])
    return dict(F=float(F), two_term=float(two), current=float(cur), triple=float(tri),
                JdotB_var=float(jnp.linalg.norm(var) / jnp.sqrt(var.size)), Bvar=float(Bvar))
