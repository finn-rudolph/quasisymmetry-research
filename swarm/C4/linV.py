"""Infinitesimal rigidity of STRONG quasisymmetry WITHOUT force balance at a Killing-symmetric seed.

Linearising  div B = 0, div u = 0, [u,B] = 0, S_u B = 0  at (B0, xi) with xi Killing gives, for v = delta u,

    V(B0) = { v : div v = 0,  (B0.grad) v + (grad v) B0 = 0 }      (4 first-order equations, 3 unknowns),

and every v in V(B0) extends to a deformation (delta B solves L_xi dB = [B0, v] locally).
Killing v are the trivial solutions (dimension 6).  We count formal power-series solutions by prolongation:
d(K) = dim of K-jets of solutions of the system imposed to degree N-1.

Run: swarm/sw run C4 linV.py [N]
"""
import sys
import numpy as np
import jax
import jax.numpy as jnp
from pjets import PAlg
from prigidity import kernel, proj_rank

jax.config.update("jax_enable_x64", True)


def seed_axi(A, x0, cpsi, cC):
    """B0 ~ xi x grad Psi + C xi (direction only matters), Psi and C polynomials in s = x^2+y^2 and z."""
    X, Y, Z = (A.var(ax, x0[ax]) for ax in range(3))
    s = A.mul(X, X) + A.mul(Y, Y)

    def pol(c):
        out = A.const(0.0)
        for (i, j), cij in c.items():
            t = A.const(cij)
            for _ in range(i):
                t = A.mul(t, s)
            for _ in range(j):
                t = A.mul(t, Z)
            out = out + t
        return out
    Psi, C = pol(cpsi), pol(cC)
    xi = [-Y, X, A.const(0.0)]
    g = A.grad(Psi)
    cr = A.cross(xi, g)
    return [cr[i] + A.mul(C, xi[i]) for i in range(3)]


def seed_trans(A, x0, fpsi, fC):
    """B0 = e_z x grad Psi(x,y) + C(x,y) e_z."""
    X, Y, Z = (A.var(ax, x0[ax]) for ax in range(3))
    Psi, C = fpsi(A, X, Y), fC(A, X, Y)
    g = A.grad(Psi)
    return [-g[1], g[0], C]


def seed_helical(A, x0, k, cpsi, cC):
    """xi = e_z + k (-y, x, 0); invariants s = x^2+y^2 and (x cos kz + y sin kz, -x sin kz + y cos kz) -> use
    q1 = Re[(x+iy)^2 e^{-2ikz}] via series of cos/sin."""
    X, Y, Z = (A.var(ax, x0[ax]) for ax in range(3))
    s = A.mul(X, X) + A.mul(Y, Y)
    # cos(2kz), sin(2kz) series about z0
    z0 = x0[2]
    dz = Z - A.const(z0)
    c, sn = A.const(0.0), A.const(0.0)
    term = A.const(1.0)
    import math
    for n in range(A.N + 1):
        coef_c = math.cos(2 * k * z0 + n * math.pi / 2) * (2 * k) ** n / math.factorial(n)
        coef_s = math.sin(2 * k * z0 + n * math.pi / 2) * (2 * k) ** n / math.factorial(n)
        c = c + coef_c * term
        sn = sn + coef_s * term
        term = A.mul(term, dz)
    re2 = A.mul(X, X) - A.mul(Y, Y)
    im2 = 2 * A.mul(X, Y)
    q = A.mul(re2, c) + A.mul(im2, sn)
    Psi = cpsi[0] * s + cpsi[1] * A.mul(s, s) + cpsi[2] * q
    C = A.const(cC[0]) + cC[1] * s + cC[2] * q
    xi = [-k * Y, k * X, A.const(1.0)]
    g = A.grad(Psi)
    cr = A.cross(xi, g)
    return [cr[i] + A.mul(C, xi[i]) for i in range(3)]


def count(A, B0, label):
    n, N = A.n, A.N
    ne = A.nd[N - 1]

    def res(y):
        v = [y[i * n:(i + 1) * n] for i in range(3)]
        out = [A.div(v)[:ne]]
        for i in range(3):
            t = sum(A.mul(B0[j], A.d(v[i], j)) + A.mul(A.d(v[j], i), B0[j]) for j in range(3))
            out.append(t[:ne])
        return jnp.concatenate(out)

    J = np.asarray(jax.jacfwd(res)(jnp.zeros(3 * n)))
    Z, r, gap, dc = kernel(J)
    degy = np.concatenate([A.deg] * 3)
    print(f"== {label}: N={N}, unknowns {3*n}, equations {4*ne}, kernel dim {Z.shape[1]}, gap {gap[0]:.1e}/{gap[1]:.1e}")
    out = []
    for K in range(0, N - 1):
        rk, lo, hi = proj_rank(Z, degy <= K)
        out.append(rk)
        print(f"   K={K}: d={rk}   (sv {lo:.1e}/{hi:.1e})")
    return out


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    rho = 0.3
    A = PAlg(N, rho)
    x0 = (1.05, 0.31, 0.17)
    # generic axisymmetric strong-QS seed without force balance: Psi(s,z), C(s,z) generic
    B0 = seed_axi(A, x0, {(1, 0): 0.7, (2, 0): -0.3, (0, 2): 0.9, (1, 1): 0.2, (1, 2): -0.4, (0, 3): 0.15},
                  {(0, 0): 1.3, (1, 0): 0.4, (0, 1): -0.6, (0, 2): 0.25, (1, 1): 0.3})
    count(A, B0, "axisymmetric, generic Psi(s,z), C(s,z)")
    # C a function of Psi (constant C)
    B0 = seed_axi(A, x0, {(1, 0): 0.7, (2, 0): -0.3, (0, 2): 0.9, (1, 1): 0.2, (1, 2): -0.4, (0, 3): 0.15},
                  {(0, 0): 1.3})
    count(A, B0, "axisymmetric, generic Psi, C const")
    B0 = seed_axi(A, x0, {(1, 0): 0.7, (2, 0): -0.3, (0, 2): 0.9, (1, 1): 0.2, (1, 2): -0.4, (0, 3): 0.15},
                  {})
    count(A, B0, "axisymmetric, generic Psi, C = 0 (poloidal field)")
    B0 = seed_helical(A, x0, 0.6, (0.5, 0.2, 0.3), (-1.0, 0.3, 0.2))
    count(A, B0, "helical, generic")
    B0 = seed_trans(A, x0, lambda A, X, Y: 0.5 * A.mul(X, X) + 0.8 * A.mul(Y, Y) + 0.3 * A.mul(A.mul(X, X), Y),
                    lambda A, X, Y: A.const(1.0) + 0.3 * A.mul(X, Y) + 0.2 * A.mul(X, X))
    count(A, B0, "translation, generic")
