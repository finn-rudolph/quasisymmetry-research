"""Jet analysis at an isodynamic, doubly symmetric seed: the screw pinch
    B = (j/2) r e_theta + b0 e_z,   p = p0 - j^2 r^2 / 4     (|B| is a flux function).

Isodynamic equilibria are trivially quasisymmetric, so they form their own stratum of the
quasisymmetric-MHS jet variety.  We (1) count first-order deformations, (2) run the
nonlinear search from perturbed starts and test the converged jets for Killing symmetry
and for the isodynamic property  grad|B|^2 x grad(psi) = 0.

Run:  .venv/bin/python src/pscrew.py [N]
"""
import sys
import time
import numpy as np
import jax.numpy as jnp
from pjets import System
from prigidity import counts
from psearch import lm_solve


def seed_screw(S, x0, j, b0):
    A = S.A
    X, Y, Z = (A.var(ax, x0[ax]) for ax in range(3))
    B = [-(j / 2) * Y, (j / 2) * X, A.const(b0)]
    psi = (-(j**2) / 4 * (A.mul(X, X) + A.mul(Y, Y))).at[0].set(0.0)
    return S.fit_c(S.pack(B, psi, jnp.zeros(S.npf)))


def isodynamic_defect(S, y, K):
    """|grad|B|^2 x grad psi| restricted to degree <= K-1, relative to |grad|B|^2| |grad psi|."""
    A = S.A
    B, psi, c = S.unpack(jnp.asarray(y))
    g2 = A.grad(A.dot(B, B))
    gp = A.grad(psi)
    cr = A.cross(g2, gp)
    n = A.nd[K - 1]
    num = np.sqrt(sum(float(jnp.sum(c_[:n] ** 2)) for c_ in cr))
    den = np.sqrt(sum(float(jnp.sum(c_[:n] ** 2)) for c_ in g2) * sum(float(jnp.sum(c_[:n] ** 2)) for c_ in gp))
    return num / max(den, 1e-300)


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    x0, rho = (0.9, 0.35, 0.2), 0.3
    S = System(N, rho)
    y0 = np.asarray(seed_screw(S, x0, 1.2, 0.8))
    kv0 = jnp.asarray([-x0[1], x0[0], 0.0, 0.0, 0.0, 1.0])
    print(f"screw pinch seed: N={N}; residual QS-MHS {float(jnp.max(jnp.abs(S.F_qs(jnp.asarray(y0))))):.1e}, "
          f"isodynamic defect {isodynamic_defect(S, y0, N - 2):.1e}, Killing defect {S.killing_defect(jnp.asarray(y0), N - 2)[0]:.1e}")
    print("   K : d_MHS  d_QS   (d_sym = -1: not computed, the seed has a two-parameter family of Killing fields"
          " and non-unique profiles C, D; see piso.py for the isodynamic counts)")
    counts(S, jnp.asarray(y0))
    rng = np.random.default_rng(3)
    low = S.degy <= 3
    for amp in (0.03, 0.2):
        for trial in range(2):
            t0 = time.time()
            pert = np.zeros(S.ny)
            pert[low] = amp * rng.standard_normal(int(low.sum())) * np.abs(y0[low]).mean()
            y, hist = lm_solve(S, y0 + pert, iters=120)
            kd = [S.killing_defect(jnp.asarray(y), K)[0] for K in range(3, N - 2)]
            idf = [isodynamic_defect(S, y, K) for K in range(3, N - 2)]
            print(f"\namplitude {amp} trial {trial}: LM {len(hist) - 1} its, |F| {hist[0]:.1e} -> {hist[-1]:.1e} ({time.time() - t0:.0f} s)")
            print("   Killing defect K=3..%d: %s" % (N - 3, " ".join(f"{d:.1e}" for d in kd)))
            print("   isodynamic defect      : %s" % " ".join(f"{d:.1e}" for d in idf), flush=True)
            if hist[-1] < 1e-9:
                rows, _ = counts(S, jnp.asarray(y), verbose=False)
                print("   d_QS(K), K=2..%d: %s" % (N - 3, [r[2] for r in rows[2:N - 2]]), flush=True)
