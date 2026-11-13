"""Linearised STRONG quasisymmetry (no force balance) at an explicit solution (B, u):

    div dB = 0, div du = 0, [du, B] + [u, dB] = 0, S_du B + S_u dB = 0.

Formal count d(K) = dim of K-jets of solutions (dB, du), system imposed to degree N-1.
Purpose: is the non-Killing family P1' (planar shear) isolated among strong-QS solutions (growth of d(K)
linear in K: functions of one variable) or part of something bigger (quadratic growth)?

Run: swarm/sw run C4 swarm/C4/lin_strongqs.py [N]
"""
import sys
import numpy as np
import jax
import jax.numpy as jnp
from pjets import PAlg
from prigidity import kernel, proj_rank

jax.config.update("jax_enable_x64", True)


def polyser(A, c, s):
    out = A.const(c[-1])
    for cj in c[-2::-1]:
        out = A.mul(out, s) + A.const(cj)
    return out


def dpoly(c):
    return [j * c[j] for j in range(1, len(c))]


def base_P1(A, x0, kc, fc, gc):
    """P1': chi = x - Gam(y), psi = z - f(chi), B = k(psi)(Gam'(y),1,0), u = (1,0,f'(chi))."""
    X, Y, Z = (A.var(ax, x0[ax]) for ax in range(3))
    Gam = polyser(A, gc, Y)
    dGam = polyser(A, dpoly(gc), Y)
    chi = X - Gam
    psi = Z - polyser(A, fc, chi)
    kk = polyser(A, kc, psi)
    B = [A.mul(kk, dGam), kk, A.const(0.0)]
    u = [A.const(1.0), A.const(0.0), polyser(A, dpoly(fc), chi)]
    return B, u


def base_axi(A, x0, cpsi, cC):
    """Killing seed: B = (xi x grad Psi + C xi)/|xi|^2, u = xi = (-y, x, 0); Psi, C polynomial in s=x^2+y^2, z."""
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
    cr = A.cross(xi, A.grad(Psi))
    inv = A.inv(s)
    return [A.mul(cr[i] + A.mul(C, xi[i]), inv) for i in range(3)], xi


def residual_nl(A, B, u, ne):
    d, mul = A.d, A.mul
    out = [A.div(B)[:ne], A.div(u)[:ne]]
    for i in range(3):
        out.append(sum(mul(u[j], d(B[i], j)) - mul(B[j], d(u[i], j)) for j in range(3))[:ne])
    for i in range(3):
        out.append(sum(mul(B[j], d(u[i], j)) + mul(d(u[j], i), B[j]) for j in range(3))[:ne])
    return jnp.concatenate(out)


def count(A, B, u, label, Kmax=None):
    n, N = A.n, A.N
    ne = A.nd[N - 1]
    y0 = jnp.concatenate(B + u)

    def res(y):
        Bs = [y[i * n:(i + 1) * n] for i in range(3)]
        us = [y[(3 + i) * n:(4 + i) * n] for i in range(3)]
        return residual_nl(A, Bs, us, ne)

    r0 = float(jnp.max(jnp.abs(res(y0))))
    J = np.asarray(jax.jacfwd(res)(y0))
    Z, r, gap, dc = kernel(J)
    degy = np.concatenate([A.deg] * 6)
    print(f"== {label}: N={N}, base residual {r0:.1e}, unknowns {6*n}, equations {8*ne}, kernel {Z.shape[1]}, gap {gap[0]:.1e}/{gap[1]:.1e}")
    ds = []
    for K in range(0, (Kmax or N - 2) + 1):
        rk, lo, hi = proj_rank(Z, degy <= K)
        ds.append(rk)
        print(f"   K={K}: d={rk}   (sv {lo:.1e}/{hi:.1e})")
    d1 = np.diff(ds)
    print("   first differences:", list(d1), " second:", list(np.diff(d1)))
    return ds


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    A = PAlg(N, 0.3)
    x0 = (0.31, 0.47, 0.23)
    B, u = base_P1(A, x0, [1.0, 0.6, 0.3, -0.2], [0.0, 0.4, 0.7, -0.3, 0.2], [0.0, 0.5, 0.8, 0.25, -0.15])
    count(A, B, u, "P1' generic (k, f, Gam cubic/quartic)")
    if len(sys.argv) > 2 and sys.argv[2] == "p1only":
        sys.exit(0)
    B, u = base_axi(A, (1.05, 0.31, 0.17), {(1, 0): 0.7, (2, 0): -0.3, (0, 2): 0.9, (1, 1): 0.2, (1, 2): -0.4, (0, 3): 0.15},
                    {(0, 0): 1.3, (1, 0): 0.4, (0, 1): -0.6, (0, 2): 0.25, (1, 1): 0.3})
    count(A, B, u, "Killing axisymmetric generic (control: 2 functions of 2 variables)")
