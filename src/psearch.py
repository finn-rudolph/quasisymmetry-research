"""Nonlinear search for non-symmetric quasisymmetric-MHS solution jets.

Levenberg-Marquardt on the prolonged polynomial system F_qs(y) = 0 (jets of degree N)
starting from non-symmetric points; for each converged jet we report
  * the Killing defect of its K-jet (0 <=> invariant under a Euclidean Killing field),
  * the local dimension count d_QS(K) (3K+9 on the symmetric component).

Run:  .venv/bin/python src/psearch.py [N] [amplitude ...]
"""
import sys
import time
import numpy as np
import jax.numpy as jnp
from pjets import System
from prigidity import equilibrate, counts


def lm_solve(S, y, iters=80, lam=1e-2, tol=1e-13, verbose=False):
    """Minimum-norm Levenberg-Marquardt for the underdetermined system F_qs(y) = 0."""
    y = np.asarray(y, dtype=float)
    F = np.asarray(S.F_qs(jnp.asarray(y)))
    _, dc = equilibrate(np.asarray(S.J_qs(jnp.asarray(y))))
    hist = [np.linalg.norm(F)]
    for it in range(iters):
        J = np.asarray(S.J_qs(jnp.asarray(y))) * dc[None, :]
        JJt = J @ J.T
        scale = np.trace(JJt) / len(F)
        for _ in range(12):
            step = -dc * (J.T @ np.linalg.solve(JJt + lam * scale * np.eye(len(F)), F))
            Fn = np.asarray(S.F_qs(jnp.asarray(y + step)))
            if np.linalg.norm(Fn) < hist[-1]:
                y, F = y + step, Fn
                lam = max(lam / 4, 1e-14)
                break
            lam *= 6
        else:
            break
        hist.append(np.linalg.norm(F))
        if verbose:
            print(f"      it {it:3d}  |F| = {hist[-1]:.3e}  lam = {lam:.1e}")
        if hist[-1] < tol:
            break
    return y, hist


def report(S, y, tag):
    N = S.N
    B, psi, c = S.unpack(jnp.asarray(y))
    b0 = np.array([float(B[i][0]) for i in range(3)])
    g0 = np.array([float(psi[1 + j]) for j in range(3)]) / S.A.rho     # degree-1 monomials follow the constant
    defects = [S.killing_defect(jnp.asarray(y), K)[0] for K in range(3, N - 1)]
    print(f"   {tag}: |B(x0)|={np.linalg.norm(b0):.3f} |grad psi|~{np.linalg.norm(g0):.3f}  "
          f"Killing defect K=3..{N - 2}: " + " ".join(f"{d:.1e}" for d in defects))
    return defects


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    amps = [float(a) for a in sys.argv[2:]] or [0.02, 0.1, 0.3]
    x0, rho, params = (1.05, 0.31, 0.17), 0.35, (1.3, 0.7, -0.45, 0.11, 1.9)
    S = System(N, rho)
    y0 = np.asarray(S.seed_axisym(x0, *params))
    report(S, y0, "symmetric seed")
    rng = np.random.default_rng(0)
    low = S.degy <= 3                         # perturb the 3-jet of (B, psi)
    for amp in amps:
        for trial in range(2):
            t0 = time.time()
            pert = np.zeros(S.ny)
            pert[low] = amp * rng.standard_normal(int(low.sum())) * np.abs(y0[low]).mean()
            ystart = y0 + pert
            print(f"\namplitude {amp}, trial {trial}: |F| at start {np.linalg.norm(S.F_qs(jnp.asarray(ystart))):.2e}")
            report(S, ystart, "start    ")
            y, hist = lm_solve(S, ystart)
            print(f"   LM: {len(hist) - 1} iterations, |F| {hist[0]:.2e} -> {hist[-1]:.2e}, "
                  f"moved {np.linalg.norm((y - ystart)[low]) / np.linalg.norm(pert[low]):.2f} x perturbation, "
                  f"{time.time() - t0:.0f} s")
            report(S, y, "converged")
            if hist[-1] < 1e-10:
                rows, _ = counts(S, jnp.asarray(y), verbose=False)
                print("   d_QS(K), K=2..%d: %s   (symmetric component: %s)" % (
                    N - 3, [r[2] for r in rows[2:N - 2]], [4 * K + 8 for K in range(2, N - 2)]))
