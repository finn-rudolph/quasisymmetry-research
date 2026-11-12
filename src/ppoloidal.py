"""Rigidity counts at a purely poloidal axisymmetric seed (I = 0, so J.B = 0 and C = D = 0):
the member of the 'zero parallel current' class, where the symmetry vector is perpendicular to B.

Run:  .venv/bin/python src/ppoloidal.py [N]
"""
import sys
import jax.numpy as jnp
from pjets import System
from prigidity import counts

if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    x0, rho = (1.05, 0.31, 0.17), 0.35
    S = System(N, rho)
    y0 = S.seed_axisym(x0, 1.3, 0.0, -0.45, 0.11, 0.0)
    kv0 = jnp.asarray([-x0[1], x0[0], 0.0, 0.0, 0.0, 1.0])
    B, psi, c = S.unpack(y0)
    print(f"purely poloidal seed: N={N}; residual QS-MHS {float(jnp.max(jnp.abs(S.F_qs(y0)))):.1e}; "
          f"max |profile coefficients C, D| = {float(jnp.max(jnp.abs(c))):.1e}")
    print("   K : d_MHS  d_QS  d_sym")
    counts(S, y0, kv0)


def residual_similarity(S, y, kv):
    """Invariance under a homothety k = a + w x r + sigma r with field weights (cf. jets.py):
    [k, B] + (sigma - beta) B = 0 and k.grad psi = 2 beta psi + delta;  kv = (a, w, sigma, beta, delta)."""
    A, ne = S.A, S.ne
    B, psi, c = S.unpack(y)
    a, w, sigma, beta, delta = kv[:3], kv[3:6], kv[6], kv[7], kv[8]
    r = [A.var(ax, 0.0) for ax in range(3)]
    wr = [w[1] * r[2] - w[2] * r[1], w[2] * r[0] - w[0] * r[2], w[0] * r[1] - w[1] * r[0]]
    k = [A.const(a[i]) + wr[i] + sigma * r[i] for i in range(3)]
    kgB = [sum(A.mul(k[j], A.d(B[i], j)) for j in range(3)) for i in range(3)]
    wxB = [w[1] * B[2] - w[2] * B[1], w[2] * B[0] - w[0] * B[2], w[0] * B[1] - w[1] * B[0]]
    kpsi = sum(A.mul(k[j], A.d(psi, j)) for j in range(3)) - 2 * beta * psi - A.const(delta)
    return jnp.concatenate([t[:ne] for t in [kgB[i] - wxB[i] - beta * B[i] for i in range(3)] + [kpsi]])


if __name__ == "__main__":
    import numpy as np
    import jax
    from prigidity import kernel, proj_rank
    kv9 = jnp.concatenate([kv0, jnp.zeros(3)])
    Jq = np.asarray(S.J_qs(y0))
    Ky, Kk = (np.asarray(a) for a in jax.jacfwd(lambda y, kv: residual_similarity(S, y, kv), argnums=(0, 1))(y0, kv9))
    Z = kernel(np.block([[Jq, np.zeros((Jq.shape[0], 9))], [Ky, Kk]]))[0]
    print("QS + homothety-invariant (rotation + dilation with weights), d_sim(K), K=0..7:",
          [proj_rank(Z[: S.ny], S.jet_mask(K))[0] for K in range(8)])
    # J.B = 0 equilibria are quasisymmetric: count MHS deformations that keep J.B = 0
    def residual_jb(y):
        A = S.A
        B, psi, c = S.unpack(y)
        return jnp.concatenate([S.residual_mhs(y), A.dot(A.curl(B), B)[: S.ne]])
    Zj = kernel(np.asarray(jax.jacfwd(residual_jb)(y0))[:, : S.nyc])[0]
    print("MHS with J.B = 0, d(K), K=0..7:", [proj_rank(Zj, S.jet_mask(K)[: S.nyc])[0] for K in range(8)])
