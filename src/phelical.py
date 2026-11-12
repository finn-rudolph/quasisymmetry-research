"""Formal rigidity counts at an exact helically symmetric (quasi-helical) equilibrium.

Seed (helical.py / helical_derive.py):
    psi_h = a2 r^2 + a4 r^4 + delta r I_2'(2 k r) cos(2 (theta - k z)),
    B = (u x grad psi_h + C u)/(1 + k^2 r^2),  u = e_z + k r e_theta,  p = P1 psi_h.

Run:  .venv/bin/python src/phelical.py [N]
"""
import sys
import math
import numpy as np
import mpmath as mp
import jax.numpy as jnp
from pjets import System, PAlg
from prigidity import counts


def compose(A, f_derivs, s):
    """Series of f(s): f_derivs[j] = f^(j)(s0) with s0 the constant term of s."""
    c = jnp.asarray([f_derivs[j] / math.factorial(j) for j in range(A.N + 1)])
    return A.poly(c, s.at[0].set(0.0))


def seed_helical(S, x0, k=0.6, Ch=-1.0, P1=-0.5, delta=0.35):
    # B involves grad(psi_h), which loses the top degree: build the seed one degree higher and truncate
    A, N = PAlg(S.N + 1, S.A.rho), S.N + 1
    a2, a4 = -Ch * k / 2 - P1 / 4, -P1 * k**2 / 8
    X, Y, Z = (A.var(ax, x0[ax]) for ax in range(3))
    s = A.mul(X, X) + A.mul(Y, Y)
    r = A.sqrt(s)
    inv_s = A.inv(s)
    t = 2 * k * r
    t0, z0 = float(t[0]), x0[2]
    mp.mp.dps = 40
    # exact derivatives of I_2'(t): I_n^(j) = 2^-j sum_i binom(j, i) I_{n-j+2i}
    dI = lambda n, j: sum(mp.binomial(j, i) * mp.besseli(abs(n - j + 2 * i), t0) for i in range(j + 1)) / 2**j
    G = compose(A, [float(dI(2, j + 1)) for j in range(N + 1)], t)                              # I_2'(t)
    cz = compose(A, [(2 * k) ** j * math.cos(2 * k * z0 + j * math.pi / 2) for j in range(N + 1)], Z)
    sz = compose(A, [(2 * k) ** j * math.sin(2 * k * z0 + j * math.pi / 2) for j in range(N + 1)], Z)
    c2 = A.mul(A.mul(X, X) - A.mul(Y, Y), inv_s)
    s2 = 2 * A.mul(A.mul(X, Y), inv_s)
    psih = a2 * s + a4 * A.mul(s, s) + delta * A.mul(A.mul(r, G), A.mul(c2, cz) + A.mul(s2, sz))
    u = [-k * Y, k * X, A.const(1.0)]
    inv_u2 = A.inv(A.const(1.0) + k**2 * s)
    uxg = A.cross(u, A.grad(psih))
    B = [A.mul(uxg[i] + Ch * u[i], inv_u2)[: S.n] for i in range(3)]
    psi = (P1 * psih).at[0].set(0.0)[: S.n]
    return S.fit_c(S.pack(B, psi, jnp.zeros(S.npf)))


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    k = 0.6
    x0, rho = (0.55, 0.2, 0.3), 0.2
    S = System(N, rho)
    y0 = seed_helical(S, x0, k=k)
    kv0 = jnp.asarray([-k * x0[1], k * x0[0], 1.0, 0.0, 0.0, k])       # u = e_z + k zhat x x
    print(f"helical seed: N={N}; residuals QS-MHS {float(jnp.max(jnp.abs(S.F_qs(y0)))):.1e}  "
          f"MHS {float(jnp.max(jnp.abs(S.F_mhs(y0)))):.1e}  Killing {float(jnp.max(jnp.abs(S.F_kill(y0, kv0)))):.1e}")
    print("   K : d_MHS  d_QS  d_sym")
    counts(S, y0, kv0)
