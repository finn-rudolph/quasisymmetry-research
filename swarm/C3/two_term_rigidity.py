"""Local theory of the STANDARD (Boozer / two-term) quasisymmetry without ergodicity:
    div B = 0,  J x B = grad psi,  (B x grad psi).grad|B|^2 = C(psi) B.grad|B|^2          (system TT)
This is weaker than the one-system form (which adds D = D(psi), i.e. (B x grad psi).grad D = 0); the two agree
on ergodic surfaces but not when all field lines are closed. Counts first-order deformations of an
axisymmetric seed: d_MHS, d_TT, d_sym (TT + Killing), to compare with d_QS = d_sym = 4K+8 of the one-system form.
Usage: two_term_rigidity.py [N] [seed]"""
import sys
import numpy as np
import jax.numpy as jnp
from pjets import System
from prigidity import counts


class SystemTT(System):
    def __init__(self, N, rho=1.0):
        super().__init__(N, rho, restricted=True)      # N+1 profile coefficients: C only

    def residual_qs(self, y):
        A, ne = self.A, self.ne
        B, psi, c = self.unpack(y)
        g = A.grad(psi)
        b2 = A.dot(B, B)
        gb2 = A.grad(b2)
        JxB = A.cross(A.curl(B), B)
        C = A.poly(c, psi)
        tt = A.dot(A.cross(B, g), gb2) - A.mul(C, A.dot(B, gb2))
        return jnp.concatenate([t[:ne] for t in [A.div(B)] + [JxB[i] - g[i] for i in range(3)] + [tt]])


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    seeds = {
        "solovev": ((1.05, 0.31, 0.17), 0.35, (1.3, 0.7, -0.45, 0.11, 1.9)),
        "iota2": ((0.95, 0.25, 0.1), 0.25, (2.0, 2.0, -0.5, 0.0, 0.0)),
    }
    name = sys.argv[2] if len(sys.argv) > 2 else "solovev"
    x0, rho, params = seeds[name]
    S = SystemTT(N, rho)
    S0 = System(N, rho)
    y_full = S0.seed_axisym(x0, *params)                       # seed with one-system profiles
    y0 = S.fit_c(jnp.concatenate([y_full[: S.nyc], jnp.zeros(S.npf)]))
    kv0 = jnp.asarray([-x0[1], x0[0], 0.0, 0.0, 0.0, 1.0])
    print(f"== {name}: N={N}, unknowns {S.ny}; seed residual TT {float(jnp.max(jnp.abs(S.F_qs(y0)))):.1e}, "
          f"Killing {float(jnp.max(jnp.abs(S.F_kill(y0, kv0)))):.1e}")
    print("   K : d_MHS  d_TT  d_sym")
    counts(S, y0, kv0)
