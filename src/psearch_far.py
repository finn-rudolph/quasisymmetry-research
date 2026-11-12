"""Nonlinear jet search started far from symmetric solutions.

Starts: (a) large random perturbations of a symmetric seed, (b) Taylor jets of Landreman's
exact non-axisymmetric (non-quasisymmetric) equilibria, (c) the same with random perturbations.
For every converged quasisymmetric-MHS jet the Killing defect tells whether it is symmetric.

Run:  .venv/bin/python src/psearch_far.py [N]
"""
import sys
import time
import numpy as np
import jax.numpy as jnp
from pjets import System
from prigidity import counts
from psearch import lm_solve, report


def family1_jet(S, x0, eps):
    """Jet of Landreman's iota=2 family (exact MHS, not QS for eps != 0); psi = p - p(x0) = -2 psi_L."""
    A = S.A
    a, b = np.sqrt(1 + eps), np.sqrt(1 - eps)
    X, Y, Z = (A.var(ax, x0[ax]) for ax in range(3))
    s = A.mul(X, X) / a**2 + A.mul(Y, Y) / b**2
    one = A.const(1.0)
    F = A.sqrt(one - A.mul(one - s, one - s) - 4 * A.mul(Z, Z))
    inv_s = A.inv(s)
    B = [A.mul(2 * A.mul(Z, X) - (a / b) * A.mul(F, Y), inv_s),
         A.mul(2 * A.mul(Z, Y) + (b / a) * A.mul(F, X), inv_s),
         one - s]
    psiL = (A.mul(X, X) + A.mul(Y, Y) + 4 * A.mul(Z, Z) + A.dot(B, B)) / 4
    psi = (-2 * psiL).at[0].set(0.0)
    return S.fit_c(S.pack(B, psi, jnp.zeros(S.npf)))


def run(S, ystart, tag, iters=150):
    t0 = time.time()
    y = np.asarray(ystart)
    print(f"\n{tag}: |F_qs| at start {np.linalg.norm(S.F_qs(jnp.asarray(y))):.2e}, "
          f"|F_mhs| {np.linalg.norm(S.F_mhs(jnp.asarray(y))):.2e}", flush=True)
    d0 = report(S, y, "start    ")
    y, hist = lm_solve(S, y, iters=iters)
    low = S.degy <= 3
    print(f"   LM: {len(hist) - 1} iterations, |F| {hist[0]:.2e} -> {hist[-1]:.2e}, "
          f"relative change of 3-jet {np.linalg.norm((y - ystart)[low]) / np.linalg.norm(np.asarray(ystart)[low]):.3f}, "
          f"{time.time() - t0:.0f} s", flush=True)
    d1 = report(S, y, "converged")
    if hist[-1] < 1e-9:
        rows, _ = counts(S, jnp.asarray(y), verbose=False)
        N = S.N
        print("   d_QS(K), K=2..%d: %s   (symmetric: %s)" % (
            N - 3, [r[2] for r in rows[2:N - 2]], [4 * K + 8 for K in range(2, N - 2)]), flush=True)
    return y, hist


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    rng = np.random.default_rng(1)
    x0, rho, params = (1.05, 0.31, 0.17), 0.35, (1.3, 0.7, -0.45, 0.11, 1.9)
    S = System(N, rho)
    y0 = np.asarray(S.seed_axisym(x0, *params))
    low = S.degy <= 3
    scale = np.abs(y0[low]).mean()
    # (b) Landreman family 1, strongly non-axisymmetric
    S1 = System(N, 0.2)
    for eps in (0.1, 0.4):
        yL = np.asarray(family1_jet(S1, (0.9, 0.3, 0.08), eps))
        run(S1, yL, f"Landreman family 1, eps={eps}")
    # (a) large perturbations of the symmetric seed
    for amp in (0.3, 1.0):
        for trial in range(2):
            pert = np.zeros(S.ny)
            pert[low] = amp * rng.standard_normal(int(low.sum())) * scale
            run(S, y0 + pert, f"seed + random 3-jet perturbation, amplitude {amp}, trial {trial}")
    # (c) Landreman jet plus perturbation
    yL = np.asarray(family1_jet(S1, (0.9, 0.3, 0.08), 0.4))
    lowL = S1.degy <= 3
    pert = np.zeros(S1.ny)
    pert[lowL] = 0.3 * rng.standard_normal(int(lowL.sum())) * np.abs(yL[lowL]).mean()
    run(S1, yL + pert, "Landreman eps=0.4 + 30% random perturbation")
