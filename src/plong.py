"""Long nonlinear runs from far-from-symmetric starts, with |F| and the Killing defect logged.

The gradient of psi at the base point is frozen (a normalisation that uses the rotation and
scaling symmetries of the system) so that the search cannot escape to the degenerate
stratum grad p = 0.

Run:  .venv/bin/python src/plong.py [N] [case] [iters]      case = landreman | screw
"""
import sys
import time
import numpy as np
import jax.numpy as jnp
from pjets import System
from prigidity import equilibrate
from psearch_far import family1_jet
from pscrew import seed_screw, isodynamic_defect


def lm_frozen(S, y, frozen, iters, log_every=25, lam=1e-2):
    y = np.asarray(y, dtype=float).copy()
    free = ~frozen
    F = np.asarray(S.F_qs(jnp.asarray(y)))
    _, dc = equilibrate(np.asarray(S.J_qs(jnp.asarray(y)))[:, free])
    t0 = time.time()
    for it in range(iters + 1):
        if it % log_every == 0:
            kd = [S.killing_defect(jnp.asarray(y), K)[0] for K in (3, 5, S.N - 3)]
            print(f"   it {it:5d}  |F| = {np.linalg.norm(F):.3e}  lam = {lam:.1e}  Killing defect (K=3,5,{S.N - 3}): "
                  + " ".join(f"{d:.2e}" for d in kd) + f"  isodyn {isodynamic_defect(S, y, 5):.1e}  [{time.time() - t0:.0f} s]", flush=True)
        if np.linalg.norm(F) < 1e-13:
            break
        J = np.asarray(S.J_qs(jnp.asarray(y)))[:, free] * dc[None, :]
        JJt = J @ J.T
        scale = np.trace(JJt) / len(F)
        for _ in range(14):
            step = np.zeros_like(y)
            step[free] = -dc * (J.T @ np.linalg.solve(JJt + lam * scale * np.eye(len(F)), F))
            Fn = np.asarray(S.F_qs(jnp.asarray(y + step)))
            if np.linalg.norm(Fn) < np.linalg.norm(F):
                y, F = y + step, Fn
                lam = max(lam / 3, 1e-15)
                break
            lam *= 5
        else:
            print("   line search failed (local minimum of |F|?)")
            break
    kd = [S.killing_defect(jnp.asarray(y), K)[0] for K in (3, 5, S.N - 3)]
    print(f"   final: {it} iterations, |F| = {np.linalg.norm(F):.3e}, Killing defect (K=3,5,{S.N - 3}): "
          + " ".join(f"{d:.2e}" for d in kd), flush=True)
    return y, F


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    case = sys.argv[2] if len(sys.argv) > 2 else "landreman"
    iters = int(sys.argv[3]) if len(sys.argv) > 3 else 600
    rng = np.random.default_rng(5)
    if case == "landreman":
        S = System(N, 0.2)
        y0 = np.array(family1_jet(S, (0.9, 0.3, 0.08), 0.4))
    elif case == "screw":
        S = System(N, 0.3)
        y0 = np.array(seed_screw(S, (0.9, 0.35, 0.2), 1.2, 0.8))
        low = S.degy <= 3
        y0[low] += 0.05 * rng.standard_normal(int(low.sum())) * np.abs(y0[low]).mean()
    frozen = np.zeros(S.ny, dtype=bool)
    frozen[3 * S.n: 3 * S.n + 3] = True            # the three degree-1 coefficients of psi
    print(f"case {case}, N={N}: |F_qs| {np.linalg.norm(S.F_qs(jnp.asarray(y0))):.2e}  |F_mhs| {np.linalg.norm(S.F_mhs(jnp.asarray(y0))):.2e}")
    y, F = lm_frozen(S, y0, frozen, iters)
