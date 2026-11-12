"""Isodynamic stratum: equilibria with |B| constant on flux surfaces (trivially quasisymmetric).

System:  div B = 0,  J x B = grad psi,  grad|B|^2 x grad psi = 0.
Counts first-order deformations of isodynamic seeds and compares with those that keep a
Killing symmetry.  Seeds: (a) theta-pinch B = B_z(x, y) e_z with a generic cross-section
(translation symmetric), (b) screw pinch (doubly symmetric; all helical Killing fields are tried).

Run:  .venv/bin/python src/piso.py [N]
"""
import sys
import numpy as np
import jax
import jax.numpy as jnp
from pjets import System
from prigidity import kernel, proj_rank


class SystemIso(System):
    def residual_qs(self, y):
        A, ne = self.A, self.ne
        B, psi, c = self.unpack(y)
        g = A.grad(psi)
        JxB = A.cross(A.curl(B), B)
        iso = A.cross(A.grad(A.dot(B, B)), g)
        return jnp.concatenate([t[:ne] for t in [A.div(B)] + [JxB[i] - g[i] for i in range(3)] + iso])


def tangent_jets(S, y0, kvs):
    """Kernel of the isodynamic system and, for each Killing field, of the system augmented by
    invariance; all returned in the SAME column-scaled coordinates so that spans can be combined."""
    Jq = np.asarray(S.J_qs(y0))
    Zq, _, _, dq = kernel(Jq)
    Zs = []
    for kv in kvs:
        Ky, Kk = (np.asarray(a) for a in S.J_kill(y0, kv))
        Z, _, _, dc = kernel(np.block([[Jq, np.zeros((Jq.shape[0], 6))], [Ky, Kk]]))
        Z = (Z * dc[:, None])[: S.ny] / dq[:, None]          # physical -> scaled by dq
        Zs.append(Z / np.maximum(np.linalg.norm(Z, axis=0), 1e-300))
    return Zq, Zs


def report(S, y0, kvs, name):
    print(f"\n== {name}: N={S.N}; residual {float(jnp.max(jnp.abs(S.F_qs(y0)))):.1e}; "
          f"max Killing residual {max(float(jnp.max(jnp.abs(S.F_kill(y0, kv)))) for kv in kvs):.1e}", flush=True)
    Zq, Zs = tangent_jets(S, y0, kvs)
    print("   K : d_iso   d_iso+Killing (span over the %d Killing fields tried)" % len(kvs))
    for K in range(S.N - 2):
        m = S.jet_mask(K)
        dq = proj_rank(Zq, m)[0]
        Qb = np.linalg.svd(Zq[m], full_matrices=False)[0][:, :dq]
        U = np.concatenate([Z[m] for Z in Zs], axis=1)
        U = Qb @ (Qb.T @ U)                                   # symmetric tangents lie inside the isodynamic ones
        sv = np.linalg.svd(U, compute_uv=False)
        print("  %2d : %5d %5d" % (K, dq, int(np.sum(sv > 1e-6 * sv[0]))), flush=True)


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    # (a) theta-pinch with generic cross-section
    S = SystemIso(N, 0.3)
    A = S.A
    x0 = (0.4, 0.25, 0.1)
    X, Y, Z = (A.var(ax, x0[ax]) for ax in range(3))
    X2, Y2 = A.mul(X, X), A.mul(Y, Y)
    Bz = A.const(1.0) - 0.3 * X2 - 0.5 * Y2 + 0.1 * A.mul(X2, X) + 0.07 * A.mul(X, Y2) + 0.05 * A.mul(X2, Y)
    psi = (-0.5 * A.mul(Bz, Bz)).at[0].set(0.0)
    y0 = S.pack([A.const(0.0), A.const(0.0), Bz], psi, jnp.zeros(S.npf))
    report(S, y0, [jnp.asarray([0.0, 0.0, 1.0, 0.0, 0.0, 0.0])], "theta-pinch, generic cross-section")
    # the same seed in the general quasisymmetric system (C = D = 0 there): is everything nearby isodynamic?
    from prigidity import counts
    Sq = System(N, 0.3)
    yq = Sq.fit_c(Sq.pack([A.const(0.0), A.const(0.0), Bz], psi, jnp.zeros(Sq.npf)))
    print("   same seed, quasisymmetric system: residual %.1e" % float(jnp.max(jnp.abs(Sq.F_qs(yq)))))
    print("   K : d_MHS  d_QS  d_sym")
    counts(Sq, yq, jnp.asarray([0.0, 0.0, 1.0, 0.0, 0.0, 0.0]))
    # (b) screw pinch
    S = SystemIso(N, 0.3)
    A = S.A
    x0 = (0.9, 0.35, 0.2)
    j, b0 = 1.2, 0.8
    X, Y, Z = (A.var(ax, x0[ax]) for ax in range(3))
    psi = (-(j**2) / 4 * (A.mul(X, X) + A.mul(Y, Y))).at[0].set(0.0)
    y0 = S.pack([-(j / 2) * Y, (j / 2) * X, A.const(b0)], psi, jnp.zeros(S.npf))
    kvs = [jnp.asarray([-al * x0[1], al * x0[0], be, 0.0, 0.0, al])
           for al, be in [(1, 0), (0, 1), (1, 1), (1, -1), (1, 2), (2, 1), (1, 0.37), (1, -2.3)]]
    report(S, y0, kvs, "screw pinch")
