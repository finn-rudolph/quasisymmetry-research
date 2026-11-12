"""Exact analytic 3D equilibria from refs/analytic_3d_equilibrium.tex (Landreman).

Each family provides B(x), psi(x), dp/dpsi and an explicit flux-surface
parametrisation surface(psi_or_k, poloidal angle, zeta) -> x.
"""
import jax.numpy as jnp


# ---------------------------------------------------------------- family 1
def family1(eps):
    """iota = 2 family, eq. (B_cartesian); p = pa - 2 psi."""
    a, b = jnp.sqrt(1 + eps), jnp.sqrt(1 - eps)

    def B(x):
        X, Y, Z = x
        s = X**2 / a**2 + Y**2 / b**2
        F = jnp.sqrt(1 - (1 - s) ** 2 - 4 * Z**2)
        return jnp.array([(2 * Z * X - (a / b) * F * Y) / s,
                          (2 * Z * Y + (b / a) * F * X) / s,
                          1 - s])

    def psi(x):
        X, Y, Z = x
        Bv = B(x)
        return (X**2 + Y**2 + 4 * Z**2 + jnp.dot(Bv, Bv) - 2 + eps**2) / 4

    def surface(psi0, alpha, zeta):
        u = -eps / 2 + jnp.sqrt(psi0) * jnp.cos(alpha)
        v = jnp.sqrt(psi0) * jnp.sin(alpha)
        L = jnp.sqrt((1 + jnp.sqrt(1 - 4 * (u**2 + v**2))) / 2)
        c, s = jnp.cos(zeta), jnp.sin(zeta)
        return jnp.stack([a * (L * c + (u * c + v * s) / L),
                          b * (L * s + (v * c - u * s) / L),
                          v * jnp.cos(2 * zeta) - u * jnp.sin(2 * zeta)], axis=-1)

    return dict(B=B, psi=psi, dpdpsi=-2.0, surface=surface)


# ---------------------------------------------------------------- family 2
def family2(eps, S, lam):
    """Sheared-iota family, eq. (sheared_B); p = pa - psi / lam^2."""

    def _aux(x):
        X, Y, Z = x
        w = X + 1j * Y
        wb = jnp.conj(w)
        K = wb * jnp.sqrt(1 + eps / wb**2)  # principal branch: Re(sqrt) > 0
        Xi = w * K + jnp.pi / 2 - S
        e = jnp.exp(-1j * lam * Z)
        return K, Xi, e

    def B(x):
        K, Xi, e = _aux(x)
        h = 1j * e * jnp.sin(Xi) / (2 * K)
        return jnp.array([jnp.real(h), jnp.imag(h), jnp.real(e * jnp.cos(Xi)) / lam])

    def psi(x):
        K, Xi, e = _aux(x)
        return 0.5 * (jnp.sin(lam * x[2]) ** 2 + jnp.real(e * jnp.cos(Xi)) ** 2)

    def surface(k, chi, zeta):
        """Surface psi = k^2/2; chi poloidal, zeta toroidal."""
        Xc, Yc = -k * jnp.cos(chi), k * jnp.sin(chi)
        nu = eps / 2 * jnp.sin(2 * zeta)
        sig = (S + jnp.arctan(jnp.tanh(nu) * Yc / jnp.sqrt(1 - Yc**2))
               - jnp.arcsin(Xc / jnp.sqrt(jnp.cosh(nu) ** 2 - Yc**2)))
        h = jnp.sqrt(4 * sig**2 + eps**2)
        return jnp.stack([jnp.sqrt((h - eps) / 2) * jnp.cos(zeta),
                          jnp.sqrt((h + eps) / 2) * jnp.sin(zeta),
                          -jnp.arcsin(Yc) / lam], axis=-1)

    return dict(B=B, psi=psi, dpdpsi=-1.0 / lam**2, surface=surface)
