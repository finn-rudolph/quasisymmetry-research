"""Known closed-form fields for the acceptance tests (and templates for testing a candidate).

Each function returns a dict with JAX functions B(x), psi(x), the number dpdpsi = p'(psi), and
surface(label, n) -> numpy points [n*n, 3] on the flux surface with that label.
    helical(...)    exact quasi-helically symmetric equilibrium (screw symmetry; a periodic cylinder, not a torus)
    solovev(...)    axisymmetric Solov'ev equilibrium (rotation symmetry)
    landreman1(eps) Landreman's first family (arXiv:2609.26742, refs/analytic_3d_equilibrium.tex): an exact
                    equilibrium on tori, not symmetric for eps != 0 and not quasisymmetric; also given through its
                    field-aligned coordinate map X(q) (the template for a candidate defined by a map)
"""
import numpy as np


def _grid(n, shift=0.1):
    ang = np.linspace(0, 2 * np.pi, n, endpoint=False) + shift
    A, Z = np.meshgrid(ang, ang, indexing="ij")
    return A.ravel(), Z.ravel()


def helical(k=0.6, C=-1.0, P1=-0.5, delta=0.35):
    """psi = a2 r^2 + a4 r^4 + delta r I_2'(2 k r) cos(2 (theta - k z)),  a2 = -C k/2 - P1/4,  a4 = -P1 k^2/8,
    B = (u x grad psi + C u)/(1 + k^2 r^2),  u = e_z + k r e_theta,  p = p0 + P1 psi   (from src/helical.py)."""
    import jax
    import jax.numpy as jnp
    from jax.scipy.special import i0, i1
    from scipy.special import i0 as np_i0, i1 as np_i1
    a2, a4 = -C * k / 2 - P1 / 4, -P1 * k**2 / 8

    def _psi(X, Y, Z, xp, b0, b1):
        r2 = X**2 + Y**2
        t = 2 * k * xp.sqrt(r2)
        I2 = b0(t) - 2 * b1(t) / t
        g = xp.sqrt(r2) * (b1(t) - 2 * I2 / t)                 # r I_2'(2 k r)
        c2, s2 = (X**2 - Y**2) / r2, 2 * X * Y / r2            # cos, sin of 2 theta
        return a2 * r2 + a4 * r2**2 + delta * g * (c2 * xp.cos(2 * k * Z) + s2 * xp.sin(2 * k * Z))

    def psi(x):
        return _psi(x[0], x[1], x[2], jnp, i0, i1)

    def B(x):
        u = jnp.array([-k * x[1], k * x[0], 1.0])
        return (jnp.cross(u, jax.grad(psi)(x)) + C * u) / (1 + k**2 * (x[0]**2 + x[1]**2))

    def surface(psi0, n=16):
        """psi = psi0: radius by bisection along rays of the helical angle xi, spread over one period in z."""
        pts = []
        zs = np.linspace(0, 2 * np.pi / k, n, endpoint=False)
        for xi in np.linspace(0, 2 * np.pi, n, endpoint=False) + 0.05:
            lo, hi = 1e-3, 1.5
            for _ in range(60):
                mid = 0.5 * (lo + hi)
                val = _psi(mid * np.cos(xi), mid * np.sin(xi), 0.0, np, np_i0, np_i1)
                lo, hi = (mid, hi) if val < psi0 else (lo, mid)
            th = xi + k * zs
            pts.append(np.stack([lo * np.cos(th), lo * np.sin(th), zs], axis=1))
        return np.concatenate(pts)

    return dict(B=B, psi=psi, dpdpsi=P1, surface=surface, k=k)


def solovev(c1=1.0, c2=0.6, I0=2.0):
    """Psi = c1/8 (R^2 - 1)^2 + c2/2 Z^2  (Delta* Psi = c1 R^2 + c2),  B = grad(phi) x grad(Psi) + I(Psi) grad(phi),
    I^2 = I0^2 - 2 c2 Psi.  Magnetic axis: the circle R = 1, Z = 0.  With psi = Psi: J x B = -c1 grad(psi)."""
    import jax
    import jax.numpy as jnp

    def psi(x):
        return c1 / 8 * (x[0]**2 + x[1]**2 - 1) ** 2 + c2 / 2 * x[2]**2

    def B(x):
        R2 = x[0]**2 + x[1]**2
        gphi = jnp.array([-x[1], x[0], 0.0]) / R2
        return jnp.cross(gphi, jax.grad(psi)(x)) + jnp.sqrt(I0**2 - 2 * c2 * psi(x)) * gphi

    def surface(psi0, n=16):
        t, phi = _grid(n)
        R = np.sqrt(1 + np.sqrt(8 * psi0 / c1) * np.cos(t))
        Z = np.sqrt(2 * psi0 / c2) * np.sin(t)
        return np.stack([R * np.cos(phi), R * np.sin(phi), Z], axis=1)

    return dict(B=B, psi=psi, dpdpsi=-c1, surface=surface)


def landreman1(eps):
    """Family 1 (iota = 2) of refs/analytic_3d_equilibrium.tex, eq. (B_cartesian); p = pa - 2 psi
    (from src/fields.py).  Axisymmetric for eps = 0; surfaces psi = psi0 < (1 - eps)^2 / 4."""
    import jax.numpy as jnp
    a, b = np.sqrt(1 + eps), np.sqrt(1 - eps)

    def B(x):
        X, Y, Z = x
        s = X**2 / a**2 + Y**2 / b**2
        F = jnp.sqrt(1 - (1 - s) ** 2 - 4 * Z**2)
        return jnp.array([(2 * Z * X - (a / b) * F * Y) / s, (2 * Z * Y + (b / a) * F * X) / s, 1 - s])

    def psi(x):
        X, Y, Z = x
        Bv = B(x)
        return (X**2 + Y**2 + 4 * Z**2 + jnp.dot(Bv, Bv) - 2 + eps**2) / 4

    def X(q):
        """Field-aligned coordinates q = (psi, alpha, zeta): psi(X(q)) = q[0] and B = dX/dzeta."""
        u = -eps / 2 + jnp.sqrt(q[0]) * jnp.cos(q[1])
        v = jnp.sqrt(q[0]) * jnp.sin(q[1])
        L = jnp.sqrt((1 + jnp.sqrt(1 - 4 * (u**2 + v**2))) / 2)
        c, s = jnp.cos(q[2]), jnp.sin(q[2])
        return jnp.array([a * (L * c + (u * c + v * s) / L), b * (L * s + (v * c - u * s) / L),
                          v * jnp.cos(2 * q[2]) - u * jnp.sin(2 * q[2])])

    def coordinates(psi0, n=16):
        alpha, zeta = _grid(n)
        return np.stack([np.full_like(alpha, psi0), alpha, zeta], axis=1)

    def surface(psi0, n=16):
        import jax
        return np.asarray(jax.vmap(X)(jnp.asarray(coordinates(psi0, n))))

    return dict(B=B, psi=psi, dpdpsi=-2.0, surface=surface, X=X, coordinates=coordinates)
