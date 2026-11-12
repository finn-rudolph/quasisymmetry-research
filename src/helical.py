"""Exact helically symmetric equilibrium (straight stellarator, period 2*pi/k in z).

    psi = a2 r^2 + a4 r^4 + delta r I_m'(m k r) cos(m (theta - k z)),   m = 2,
    a2 = -C k/2 - P1/4,  a4 = -P1 k^2/8,
    B = (u x grad psi + C u)/(1 + k^2 r^2),  u = e_z + k r e_theta,   p = p0 + P1 psi.

This is an exact, non-axisymmetric, quasi-helically symmetric solution with nested
flux surfaces -- but the symmetry is a Euclidean isometry and the domain is a
periodic cylinder, not a torus in R^3.   (Derivation: helical_derive.py)

Run:  .venv/bin/python src/helical.py
"""
import numpy as np
import jax
import jax.numpy as jnp
from jax.scipy.special import i0, i1
from qsdiag import make_diag, force_residual, qs_surface_metrics


def helical(k=0.6, C=-1.0, P1=-0.5, delta=0.35):
    a2, a4 = -C * k / 2 - P1 / 4, -P1 * k**2 / 8

    def psi(x):
        X, Y, Z = x
        r2 = X**2 + Y**2
        r = jnp.sqrt(r2)
        t = 2 * k * r
        I2 = i0(t) - 2 * i1(t) / t
        g = r * (i1(t) - 2 * I2 / t)                      # r I_2'(2 k r)
        c2, s2 = (X**2 - Y**2) / r2, 2 * X * Y / r2       # cos, sin of 2 theta
        return a2 * r2 + a4 * r2**2 + delta * g * (c2 * jnp.cos(2 * k * Z) + s2 * jnp.sin(2 * k * Z))

    def B(x):
        u = jnp.array([-k * x[1], k * x[0], 1.0])
        return (jnp.cross(u, jax.grad(psi)(x)) + C * u) / (1 + k**2 * (x[0]**2 + x[1]**2))

    return dict(B=B, psi=psi, dpdpsi=P1, k=k)


def surface_points(f, psi0, n=40):
    """Points on psi = psi0: solve for r along rays of the helical angle xi, then spread in z."""
    k = f["k"]
    pts = []
    for xi in np.linspace(0, 2 * np.pi, n, endpoint=False) + 0.05:
        lo, hi = 1e-3, 1.5
        for _ in range(60):
            mid = 0.5 * (lo + hi)
            val = float(f["psi"](jnp.array([mid * np.cos(xi), mid * np.sin(xi), 0.0])))
            lo, hi = (mid, hi) if val < psi0 else (lo, mid)
        for z in np.linspace(0, 2 * np.pi / k, n, endpoint=False):
            th = xi + k * z
            pts.append([lo * np.cos(th), lo * np.sin(th), z])
    return jnp.asarray(pts)


if __name__ == "__main__":
    f = helical()
    diag = make_diag(f["B"], f["psi"])
    for psi0 in (0.02, 0.1, 0.25):
        d = diag(surface_points(f, psi0))
        m = qs_surface_metrics(d)
        r = np.linalg.norm(np.asarray(surface_points(f, psi0, 12))[:, :2], axis=1)
        print(f"psi={psi0}: r in [{r.min():.3f},{r.max():.3f}]  div={float(jnp.max(jnp.abs(d['div']))):.1e} "
              f"force={force_residual(d, f['dpdpsi']):.1e}  |B| variation={m['Bvar']:.3f}  "
              f"QS residuals: two-term={m['two_term']:.1e} current={m['current']:.1e} triple={m['triple']:.1e}")
