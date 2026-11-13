"""Same count as two_term_rigidity.py for the WEAKEST form (W): MHS + triple product
(grad psi x grad|B|^2).grad(B.grad|B|^2) = 0 (C and D may vary from line to line). The triple product is
second order in B, so it is kept to degree N-2 only. Usage: weak_rigidity.py [N] [seed]"""
import sys
import jax.numpy as jnp
from pjets import System
from prigidity import counts
from two_term_rigidity import SystemTT


class SystemW(SystemTT):
    def residual_qs(self, y):
        A, ne = self.A, self.ne
        B, psi, c = self.unpack(y)
        g = A.grad(psi)
        b2 = A.dot(B, B)
        gb2 = A.grad(b2)
        JxB = A.cross(A.curl(B), B)
        tp = A.dot(A.cross(g, gb2), A.grad(A.dot(B, gb2)))
        n2 = A.nd[self.N - 2]
        return jnp.concatenate([t[:ne] for t in [A.div(B)] + [JxB[i] - g[i] for i in range(3)]] + [tp[:n2], c])


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    seeds = {
        "solovev": ((1.05, 0.31, 0.17), 0.35, (1.3, 0.7, -0.45, 0.11, 1.9)),
        "iota2": ((0.95, 0.25, 0.1), 0.25, (2.0, 2.0, -0.5, 0.0, 0.0)),
    }
    name = sys.argv[2] if len(sys.argv) > 2 else "solovev"
    x0, rho, params = seeds[name]
    S = SystemW(N, rho)
    S0 = System(N, rho)
    y_full = S0.seed_axisym(x0, *params)
    y0 = jnp.concatenate([y_full[: S.nyc], jnp.zeros(S.npf)])
    kv0 = jnp.asarray([-x0[1], x0[0], 0.0, 0.0, 0.0, 1.0])
    print(f"== (W) {name}: N={N}, unknowns {S.ny}; seed residual {float(jnp.max(jnp.abs(S.F_qs(y0)))):.1e}")
    print("   K : d_MHS  d_W  d_sym")
    counts(S, y0, kv0)
