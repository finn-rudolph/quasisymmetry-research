"""Fast version of jet_rigidity.py (packed algebra): formal infinitesimal rigidity counts.

  d_MHS(K), d_QS(K), d_sym(K) = dimension of K-jets of first-order deformations of a
  symmetric seed that extend to degree N and solve, respectively, MHS / quasisymmetric MHS /
  quasisymmetric MHS with a Euclidean Killing symmetry.

Run:  .venv/bin/python src/prigidity.py [N]
"""
import sys
import time
import numpy as np
import jax.numpy as jnp
from pjets import System


def equilibrate(J, iters=8):
    dr, dc = np.ones(J.shape[0]), np.ones(J.shape[1])
    for _ in range(iters):
        A = J * dr[:, None] * dc[None, :]
        rn = np.linalg.norm(A, axis=1); rn[rn == 0] = 1; dr /= np.sqrt(rn)
        A = J * dr[:, None] * dc[None, :]
        cn = np.linalg.norm(A, axis=0); cn[cn == 0] = 1; dc /= np.sqrt(cn)
    return dr, dc


def kernel(J, tol=1e-10):
    """Orthonormal kernel basis of J*Dc (column-scaled coordinates), rank, gap, Dc."""
    dr, dc = equilibrate(J)
    U, s, Vt = np.linalg.svd(J * dr[:, None] * dc[None, :], full_matrices=True)
    r = int(np.sum(s > tol * s[0]))
    gap = (s[r - 1] / s[0], (s[r] / s[0]) if r < len(s) else 0.0)
    return Vt[r:].T, r, gap, dc


def proj_rank(Z, mask, tol=1e-7):
    """Rank of an orthonormal kernel basis restricted to a set of jet coordinates (absolute tol)."""
    if Z.shape[1] == 0:
        return 0, 0.0, 0.0
    s = np.linalg.svd(Z[mask], compute_uv=False)
    r = int(np.sum(s > tol))
    return r, (s[r - 1] if r else 0.0), (s[r] if r < len(s) else 0.0)


def counts(S, y0, kv0=None, verbose=True):
    """Tables of d_MHS, d_QS, (d_sym) at the solution jet y0."""
    Jq = np.asarray(S.J_qs(y0))
    Jm = np.asarray(S.J_mhs(y0))
    if not np.any(Jm[:, S.nyc:]):          # plain MHS does not involve the profile coefficients c
        Jm = Jm[:, : S.nyc]
    Zq, rq, gq, dq = kernel(Jq)
    Zm, rm, gm, dm = kernel(Jm)
    Zs = None
    if kv0 is not None:
        Ky, Kk = (np.asarray(a) for a in S.J_kill(y0, kv0))
        Js = np.block([[Jq, np.zeros((Jq.shape[0], 6))], [Ky, Kk]])
        Zs, rs, gs, ds = kernel(Js)
    rows = []
    for K in range(S.N + 1):
        m = S.jet_mask(K)
        rq_, lo, hi = proj_rank(Zq, m)
        row = [K, proj_rank(Zm, m[: Jm.shape[1]])[0], rq_, proj_rank(Zs[: S.ny], m)[0] if Zs is not None else -1, lo, hi]
        rows.append(row)
        if verbose:
            print("  %2d : %5d %5d %5d    (QS projection sv %.1e / %.1e)" % tuple(row))
    return rows, dict(Zq=Zq, dq=dq, gap_q=gq)


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    t0 = time.time()
    seeds = {
        "generic Solov'ev seed": ((1.05, 0.31, 0.17), 0.35, (1.3, 0.7, -0.45, 0.11, 1.9)),
        "Landreman iota=2 seed": ((0.95, 0.25, 0.1), 0.25, (2.0, 2.0, -0.5, 0.0, 0.0)),
    }
    for name, (x0, rho, params) in seeds.items():
        S = System(N, rho)
        y0 = S.seed_axisym(x0, *params)
        kv0 = jnp.asarray([-x0[1], x0[0], 0.0, 0.0, 0.0, 1.0])
        print(f"\n== {name}: N={N}, unknowns {S.ny}, equations {5 * S.ne} ==")
        print("seed residuals: QS-MHS %.1e  MHS %.1e  Killing %.1e   Killing defect(K=N-2) %.1e" % (
            float(jnp.max(jnp.abs(S.F_qs(y0)))), float(jnp.max(jnp.abs(S.F_mhs(y0)))),
            float(jnp.max(jnp.abs(S.F_kill(y0, kv0)))), S.killing_defect(y0, N - 2)[0]))
        print("   K : d_MHS  d_QS  d_sym")
        counts(S, y0, kv0)
        print("   elapsed %.0f s" % (time.time() - t0))
