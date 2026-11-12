"""Straight closed-line equilibria of Salat & Kaiser (Phys. Plasmas 2, 3777 (1995)): are they quasisymmetric?

These are the zero-curvature seeds of the toroidal equilibria of Gomez-Serrano, Liehr & Taylor
(arXiv:2609.24739, refs/grad_conjecture_counterexamples.tex): field lines are ellipses in the planes
z = const around a straight axis on which B = 0, and the eccentricity s(z) and orientation alpha(z) of the
ellipses are free functions,

    B = grad(chi) x e_z,   chi = x^T S(z) x / 2,   S = k (cosh s + sinh s (cos 2 alpha sigma_z + sin 2 alpha sigma_x)),
    p = p0 - tr(S) chi     (det S = k^2 is what force balance requires).

Symbolic result (checked below):
    J.B = 2 alpha' (p0 - p) - 2 alpha' B^2 + k^2 s' x^T m x,     m = -sin 2 alpha sigma_z + cos 2 alpha sigma_x.
Quasisymmetry needs J.B = -C(p) - D(p) B^2 on every flux surface; the three quadratic forms p0 - p, B^2 and
x^T m x are independent unless the cross-section is circular, so the family is quasisymmetric only if s' = 0 and
alpha' = const, i.e. only if it is helically (or translationally) symmetric.  The numerical part confirms this with
the two-term residual of qsdiag.

Run:  .venv/bin/python src/salat_kaiser_check.py
"""
import sympy as sp
import jax.numpy as jnp
from qsdiag import make_diag, force_residual, qs_surface_metrics


def symbolic():
    x, y, z, k, p0 = sp.symbols("x y z k p0", real=True)
    s, al = sp.Function("s")(z), sp.Function("alpha")(z)
    sz, sx = sp.diag(1, -1), sp.Matrix([[0, 1], [1, 0]])
    S = k * (sp.cosh(s) * sp.eye(2) + sp.sinh(s) * (sp.cos(2 * al) * sz + sp.sin(2 * al) * sx))
    m = -sp.sin(2 * al) * sz + sp.cos(2 * al) * sx
    X = sp.Matrix([x, y])
    chi = (X.T * S * X)[0] / 2
    B = sp.Matrix([sp.diff(chi, y), -sp.diff(chi, x), 0])
    curl = lambda F: sp.Matrix([sp.diff(F[2], y) - sp.diff(F[1], z), sp.diff(F[0], z) - sp.diff(F[2], x),
                                sp.diff(F[1], x) - sp.diff(F[0], y)])
    J = curl(B)
    p = p0 - S.trace() * chi
    force = J.cross(B) - sp.Matrix([sp.diff(p, v) for v in (x, y, z)])
    b2 = (B.T * B)[0]
    claim = 2 * sp.diff(al, z) * (p0 - p) - 2 * sp.diff(al, z) * b2 + k**2 * sp.diff(s, z) * (X.T * m * X)[0]
    simp = lambda e: sp.simplify(sp.expand(e.rewrite(sp.exp)))
    print("symbolic: div B =", sp.simplify(sum(sp.diff(B[i], v) for i, v in enumerate((x, y, z)))),
          "| J x B - grad p =", [simp(c) for c in force],
          "| J.B - claimed formula =", simp((J.T * B)[0] - claim))


def numeric(s_fun, al_fun, k=1.0, p0=1.0):
    def S(z):
        s, a = s_fun(z), al_fun(z)
        n = jnp.array([[jnp.cos(2 * a), jnp.sin(2 * a)], [jnp.sin(2 * a), -jnp.cos(2 * a)]])
        return k * (jnp.cosh(s) * jnp.eye(2) + jnp.sinh(s) * n)

    chi = lambda r: 0.5 * r[:2] @ S(r[2]) @ r[:2]
    psi = lambda r: jnp.trace(S(r[2])) * chi(r)                      # p = p0 - psi

    def B(r):
        g = S(r[2]) @ r[:2]
        return jnp.array([g[1], -g[0], 0.0])

    # points of the surface psi = psi0, by scaling a direction in each plane z = const
    th, zz = jnp.meshgrid(jnp.linspace(0, 2 * jnp.pi, 40, endpoint=False) + 0.1,
                          jnp.linspace(0, 2 * jnp.pi, 40, endpoint=False) + 0.05, indexing="ij")
    pts = []
    for t, z in zip(th.ravel(), zz.ravel()):
        e = jnp.array([jnp.cos(t), jnp.sin(t)])
        scale = jnp.sqrt(0.3 / psi(jnp.array([e[0], e[1], z])))
        pts.append(jnp.array([scale * e[0], scale * e[1], z]))
    d = make_diag(B, psi)(jnp.stack(pts))
    m = qs_surface_metrics(d)
    return force_residual(d, -1.0), m


if __name__ == "__main__":
    symbolic()
    cases = {
        "helical  (s = 0.4, alpha = z)            ": (lambda z: 0.4 + 0 * z, lambda z: z),
        "twist varies (s = 0.4, alpha = 0.3 cos z)": (lambda z: 0.4 + 0 * z, lambda z: 0.3 * jnp.cos(z)),
        "eccentricity varies (s = 0.4+0.2 sin z)  ": (lambda z: 0.4 + 0.2 * jnp.sin(z), lambda z: 0 * z),
        "both vary                                ": (lambda z: 0.4 + 0.2 * jnp.sin(z), lambda z: z + 0.3 * jnp.cos(z)),
    }
    for name, (sf, af) in cases.items():
        f, m = numeric(sf, af)
        print(f"{name} force={f:.1e} Bvar={m['Bvar']:.3f} two-term={m['two_term']:.3e} current={m['current']:.3e}")
