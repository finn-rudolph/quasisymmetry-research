"""Nonlinear search for non-symmetric ISODYNAMIC equilibrium jets near a theta-pinch.

System (piso.SystemIso):  div B = 0,  J x B = grad psi,  grad|B|^2 x grad psi = 0.
Start: theta-pinch B = B_z(x, y) e_z with generic cross-section plus a random perturbation
of its 3-jet.  Converged jets are tested for Killing symmetry.

Run:  .venv/bin/python src/piso_search.py [N]
"""
import sys
import time
import numpy as np
import jax.numpy as jnp
from piso import SystemIso
from psearch import lm_solve
from prigidity import kernel, proj_rank

if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    S = SystemIso(N, 0.3)
    A = S.A
    x0 = (0.4, 0.25, 0.1)
    X, Y, Z = (A.var(ax, x0[ax]) for ax in range(3))
    X2, Y2 = A.mul(X, X), A.mul(Y, Y)
    Bz = A.const(1.0) - 0.3 * X2 - 0.5 * Y2 + 0.1 * A.mul(X2, X) + 0.07 * A.mul(X, Y2) + 0.05 * A.mul(X2, Y)
    psi = (-0.5 * A.mul(Bz, Bz)).at[0].set(0.0)
    y0 = np.array(S.pack([A.const(0.0), A.const(0.0), Bz], psi, jnp.zeros(S.npf)))
    rng = np.random.default_rng(11)
    low = S.degy <= 3
    for amp in (0.03, 0.1):
        for trial in range(2):
            t0 = time.time()
            pert = np.zeros(S.ny)
            pert[low] = amp * rng.standard_normal(int(low.sum())) * np.abs(y0[low]).mean()
            y, hist = lm_solve(S, y0 + pert, iters=150)
            kd = [S.killing_defect(jnp.asarray(y), K)[0] for K in range(3, N - 2)]
            kd0 = S.killing_defect(jnp.asarray(y0 + pert), 5)[0]
            print(f"amplitude {amp} trial {trial}: LM {len(hist) - 1} its, |F| {hist[0]:.1e} -> {hist[-1]:.1e} "
                  f"({time.time() - t0:.0f} s); Killing defect start {kd0:.1e}, converged K=3..{N - 3}: "
                  + " ".join(f"{d:.1e}" for d in kd), flush=True)
            if hist[-1] < 1e-11:
                Z = kernel(np.asarray(S.J_qs(jnp.asarray(y))))[0]
                print("   d_iso(K) at the converged jet, K=2..7:", [proj_rank(Z, S.jet_mask(K))[0] for K in range(2, 8)], flush=True)
