"""JAX version of vns_fields.py: exact vacuum fields of refs/vacuum_nested_surfaces.tex in web coordinates
q = (u, v, zeta), with Jacobi functions from the AGM/Landen recursion so that autodiff works in q and in the
parameters.  See vns_fields.py for the formulas.

par = (m, mg, u0, v0, delta, N, eps):  m = profile parameter k^2, mg = ellipsoid shape parameter,
N = number of profile periods (kappa L = 4 N K'(m)), eps = Gardner (Moebius) deformation.
"""
import jax
import jax.numpy as jnp

jax.config.update("jax_enable_x64", True)
NIT = 9


def agm(m):
    a, b, c = 1.0, jnp.sqrt(1 - m), jnp.sqrt(m)
    A, C = [a], [c]
    for _ in range(NIT):
        a, b, c = (a + b) / 2, jnp.sqrt(a * b), (a - b) / 2
        A.append(a)
        C.append(c)
    return A, C


def ellK(m):
    return jnp.pi / (2 * agm(m)[0][-1])


def ellipj(x, m):
    A, C = agm(m)
    phi = 2.0**NIT * A[-1] * x
    for n in range(NIT, 0, -1):
        phi = (phi + jnp.arcsin(jnp.clip(C[n] * jnp.sin(phi) / A[n], -1.0, 1.0))) / 2
    s, c = jnp.sin(phi), jnp.cos(phi)
    return s, c, jnp.sqrt(1 - m * s * s)


def sn_complex(a, bb, m):
    s, c, d = ellipj(a, m)
    s1, c1, d1 = ellipj(bb, 1 - m)
    den = c1**2 + m * s**2 * s1**2
    return s * d1 / den, c * d * s1 * c1 / den


def mobius(re, im, e):
    den = (1 + e * re) ** 2 + e**2 * im**2
    return (re * (1 + e * re) + e * im**2) / den, im / den


def period(geometry, par):
    return 2 * jnp.pi if geometry == "parab" else 8 * ellK(1 - par[1])


def comps(geometry, q, par):
    """covariant components (b, e, A) and metric functions (P, E)."""
    u, v, z = q
    m, mg, u0, v0, delta, N, eps = par
    K, Kp = ellK(m), ellK(1 - m)
    kappa = 4 * N * Kp / period(geometry, par)
    tau = kappa * z + delta
    r1, i1 = sn_complex(K + kappa * (u - u0), tau, m)
    r2, i2 = sn_complex(K + kappa * (v - v0), Kp + tau, m)
    r1, i1 = mobius(r1, i1, eps)
    r2, i2 = mobius(r2, i2, -eps)
    if geometry == "parab":
        P = jnp.cosh(u) * jnp.cosh(v)
        E = jnp.sinh(u) * jnp.sinh(v) - jnp.sin(2 * z)
    else:
        R, S, tg = (u + v) / 4, (u - v) / 4, z / 2 + ellK(1 - mg) / 2
        lam = 1 / ellipj(R, mg)[0] ** 2
        nu = mg * ellipj(S, mg)[0] ** 2
        mu = 1 - (1 - mg) * ellipj(tg, 1 - mg)[0] ** 2
        P, E = (lam - nu) / 4, (lam + nu - 2 * mu) / 4
    return i1, i2, r1 + r2, P, E


def Bup(geometry, q, par):
    b, e, A, P, E = comps(geometry, q, par)
    D, h = P**2 - E**2, E / P
    return jnp.array([b - h * e, e - h * b, A]) / D


def F(geometry, q, par):
    b, e, A, P, E = comps(geometry, q, par)
    return (b**2 + e**2 - 2 * (E / P) * b * e + A**2) / (P**2 - E**2)


def psi2(geometry, q, par):
    """the paper's label (undeformed profiles only)."""
    u, v, z = q
    m, mg, u0, v0, delta, N, eps = par
    Kp = ellK(1 - m)
    kappa = 4 * N * Kp / period(geometry, par)
    tau = kappa * z + delta
    s, c, d = ellipj(kappa * (u - u0), m)
    U = c / d
    s, c, d = ellipj(kappa * (v - v0), m)
    V = d / (jnp.sqrt(m) * c)
    sf, cf, Lf = ellipj(tau, 1 - m)
    return Lf**2 * (U - V) ** 2 / ((cf**2 + m * U**2 * sf**2) * (cf**2 + m * V**2 * sf**2))


def diag(geometry, q, par, with_T3=False):
    b, e, A, P, E = comps(geometry, q, par)
    D, h = P**2 - E**2, E / P
    B = jnp.array([b - h * e, e - h * b, A]) / D
    Ff = lambda x: F(geometry, x, par)
    Gf = lambda x: jnp.dot(Bup(geometry, x, par), jax.grad(Ff)(x))
    Hf = lambda x: jnp.dot(Bup(geometry, x, par), jax.grad(Gf)(x))
    gF, gG = jax.grad(Ff)(q), jax.grad(Gf)(q)
    n = jnp.array([b * A, -e * A, e**2 - b**2])
    ginv = jnp.array([[1, -h, 0], [-h, 1, 0], [0, 0, 1.0]]) / D
    nrm = lambda w: jnp.sqrt(w @ ginv @ w)
    nfun = lambda x: (lambda bb, ee, AA, PP, EE: jnp.array([bb * AA, -ee * AA, ee**2 - bb**2]))(*comps(geometry, x, par))
    Jn = jax.jacfwd(nfun)(q)                                    # Jn[i, j] = d_j n_i
    curl = jnp.array([Jn[2, 1] - Jn[1, 2], Jn[0, 2] - Jn[2, 0], Jn[1, 0] - Jn[0, 1]])
    sg = P * D
    divB = jnp.trace(jax.jacfwd(lambda x: (lambda bb, ee, AA, PP, EE: PP * (PP**2 - EE**2))(*comps(geometry, x, par))
                                * Bup(geometry, x, par))(q)) / sg
    gp = jax.grad(lambda x: psi2(geometry, x, par))(q)
    T = jnp.linalg.det(jnp.stack([n, gF, gG])) / sg
    out = {}
    if with_T3:
        gH = jax.grad(Hf)(q)
        out["T3norm"] = jnp.linalg.det(jnp.stack([gF, gG, gH])) / sg / (nrm(gF) * nrm(gG) * nrm(gH))
    return dict(out, F=Ff(q), G=Gf(q), A=A, D=D, div=divB / jnp.sqrt(Ff(q)), Bn=jnp.dot(B, n) / (nrm(n) * jnp.sqrt(Ff(q))),
                frob=jnp.dot(n, curl) / jnp.dot(n, n), Bgradpsi=jnp.dot(B, gp) / (nrm(gp) * jnp.sqrt(Ff(q))),
                psi_vs_n=jnp.linalg.norm(jnp.cross(gp, n)) / (jnp.linalg.norm(gp) * jnp.linalg.norm(n)),
                Tnorm=T / (nrm(n) * nrm(gF) * nrm(gG)))


def make_diag(geometry, with_T3=False):
    return jax.jit(jax.vmap(lambda q, par: diag(geometry, q, par, with_T3), in_axes=(0, None)))
