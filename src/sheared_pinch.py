"""An exact isodynamic equilibrium without any Euclidean symmetry: the 'sheared theta-pinch'.

    B = f(x, w) t(x),   t = (0, sin a(x), cos a(x)),   w = y cos a(x) - z sin a(x),
    p = p0 - f^2 / 2                                   (f > 0 and a(x) arbitrary).

Field lines are straight (direction t(x) within each plane x = const), div B = 0 because f is
constant along them, and (B.grad)B = 0, so force balance is p + B^2/2 = const.  |B| = f is
constant on the flux surfaces f = const (nested twisted tubes if the level curves of f in the
(x, w) plane are nested closed curves), hence the field is trivially quasisymmetric
(isodynamic).  J.B/B^2 = a'(x), so for linear shear a = k x the parallel current is a flux
function and the solution also satisfies the strict two-profile system (C = 0, D = -k).
The flux surfaces are open along the field (theta-pinch like), NOT toroidal.

Checks: pointwise residuals by automatic differentiation; no Killing symmetry (jet test);
residual of the jet systems of pjets.py / piso.py.

Run:  .venv/bin/python src/sheared_pinch.py
"""
import math
import numpy as np
import jax
import jax.numpy as jnp
from qsdiag import make_diag, force_residual
from pjets import System
from piso import SystemIso

K_SHEAR = 0.7


def f_profile(x, w):
    return 1.0 - 0.3 * x**2 - 0.5 * w**2 + 0.1 * x**3 + 0.07 * x * w**2 + 0.05 * x**2 * w


def make_field(alpha):
    def w_of(x):
        a = alpha(x[0])
        return x[1] * jnp.cos(a) - x[2] * jnp.sin(a)

    def B(x):
        a = alpha(x[0])
        return f_profile(x[0], w_of(x)) * jnp.array([0.0, jnp.sin(a), jnp.cos(a)])

    p = lambda x: -0.5 * f_profile(x[0], w_of(x)) ** 2          # p - p0
    return B, p


def jet(S, x0, k):
    """Taylor jet of the linear-shear solution at x0 in the conventions of pjets.System."""
    A, N = S.A, S.N
    X, Y, Z = (A.var(ax, x0[ax]) for ax in range(3))
    xs = X.at[0].set(0.0)
    cos = A.poly(jnp.asarray([k**j * math.cos(k * x0[0] + j * math.pi / 2) / math.factorial(j) for j in range(N + 1)]), xs)
    sin = A.poly(jnp.asarray([k**j * math.sin(k * x0[0] + j * math.pi / 2) / math.factorial(j) for j in range(N + 1)]), xs)
    w = A.mul(Y, cos) - A.mul(Z, sin)
    X2, W2 = A.mul(X, X), A.mul(w, w)
    f = A.const(1.0) - 0.3 * X2 - 0.5 * W2 + 0.1 * A.mul(X2, X) + 0.07 * A.mul(X, W2) + 0.05 * A.mul(X2, w)
    psi = (-0.5 * A.mul(f, f)).at[0].set(0.0)
    return S.pack([A.const(0.0), A.mul(f, sin), A.mul(f, cos)], psi, jnp.zeros(S.npf))


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    pts = jnp.asarray(rng.uniform(-0.5, 0.5, (400, 3)) * np.array([1.0, 1.0, 3.0]))
    for name, alpha in (("linear shear a = k x", lambda x: K_SHEAR * x),
                        ("nonlinear shear a = k x + 0.4 x^2 + 0.3 sin(2x)", lambda x: K_SHEAR * x + 0.4 * x**2 + 0.3 * jnp.sin(2 * x))):
        B, p = make_field(alpha)
        d = make_diag(B, p)(pts)
        gB = jax.vmap(jax.grad(lambda x: jnp.linalg.norm(B(x))))(pts)
        iso = jnp.linalg.norm(jnp.cross(gB, d["gpsi"]), axis=1) / (jnp.linalg.norm(gB, axis=1) * jnp.linalg.norm(d["gpsi"], axis=1))
        sigma = d["JdotB"] / d["modB"] ** 2
        print(f"{name}:\n   max|div B| = {float(jnp.max(jnp.abs(d['div']))):.1e}   force residual = {force_residual(d, 1.0):.1e}   "
              f"max|B.grad|B|| = {float(jnp.max(jnp.abs(d['BgB']))):.1e}   max sin(angle(grad|B|, grad p)) = {float(jnp.max(iso)):.1e}")
        print(f"   J.B/B^2 ranges over [{float(jnp.min(sigma)):.4f}, {float(jnp.max(sigma)):.4f}]"
              f"   (|B| ranges over [{float(jnp.min(d['modB'])):.3f}, {float(jnp.max(d['modB'])):.3f}])")

    x0, rho, N = (0.2, 0.15, 0.3), 0.3, 10
    Si = SystemIso(N, rho)
    yi = jet(Si, x0, K_SHEAR)
    print(f"jet at x0={x0}, N={N} (linear shear): isodynamic-MHS residual {float(jnp.max(jnp.abs(Si.F_qs(yi)))):.1e}; "
          "Killing defect K=3..7: " + " ".join(f"{Si.killing_defect(yi, K)[0]:.2e}" for K in range(3, 8)))
    Sq = System(N, rho)
    yq = Sq.fit_c(jet(Sq, x0, K_SHEAR))
    B_, psi_, c_ = Sq.unpack(yq)
    print(f"   strict two-profile quasisymmetric system: residual {float(jnp.max(jnp.abs(Sq.F_qs(yq)))):.1e} with fitted "
          f"C = {float(c_[0]):+.2e}, D = {float(c_[N + 1]):+.4f}  (expected 0 and -k = {-K_SHEAR})")
