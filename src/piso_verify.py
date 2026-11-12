"""Robustness check of the non-symmetric isodynamic solution jet found by piso_search.py.

 1. Reproduce the converged N=10 jet (theta-pinch + 10% random perturbation of the 3-jet, 4th start).
 2. Embed it in the N=12 system and re-solve: do its low-order jets persist and stay non-symmetric?
 3. Diagnostics: is the parallel current a flux function (strict quasisymmetry, two-profile system)?
    how curved are the field lines?

Run:  .venv/bin/python src/piso_verify.py
"""
import numpy as np
import jax.numpy as jnp
from pjets import System
from piso import SystemIso
from psearch import lm_solve


def theta_pinch(S, x0):
    A = S.A
    X, Y, Z = (A.var(ax, x0[ax]) for ax in range(3))
    X2, Y2 = A.mul(X, X), A.mul(Y, Y)
    Bz = A.const(1.0) - 0.3 * X2 - 0.5 * Y2 + 0.1 * A.mul(X2, X) + 0.07 * A.mul(X, Y2) + 0.05 * A.mul(X2, Y)
    psi = (-0.5 * A.mul(Bz, Bz)).at[0].set(0.0)
    return np.array(S.pack([A.const(0.0), A.const(0.0), Bz], psi, jnp.zeros(S.npf)))


def embed(S_from, S_to, y):
    """Copy a jet into a system of higher degree (monomials are ordered by degree)."""
    n0, n1 = S_from.n, S_to.n
    out = np.zeros(S_to.ny)
    for i in range(3):
        out[i * n1: i * n1 + n0] = y[i * n0:(i + 1) * n0]
    out[3 * n1: 3 * n1 + n0 - 1] = y[3 * n0: 4 * n0 - 1]
    return out


def low_jets(S, y, K):
    A = S.A
    nk = A.nd[K]
    return np.concatenate([y[i * S.n: i * S.n + nk] for i in range(3)] + [y[3 * S.n: 3 * S.n + nk - 1]])


if __name__ == "__main__":
    x0, rho = (0.4, 0.25, 0.1), 0.3
    S10 = SystemIso(10, rho)
    y0 = theta_pinch(S10, x0)
    rng = np.random.default_rng(11)
    low = S10.degy <= 3
    for _ in range(4):                                   # same random sequence as piso_search.py
        draw = rng.standard_normal(int(low.sum()))
    pert = np.zeros(S10.ny)
    pert[low] = 0.1 * draw * np.abs(y0[low]).mean()
    y10, h10 = lm_solve(S10, y0 + pert, iters=200)
    kd10 = [S10.killing_defect(jnp.asarray(y10), K)[0] for K in range(3, 8)]
    print(f"N=10: |F| {h10[0]:.1e} -> {h10[-1]:.1e} in {len(h10) - 1} its; Killing defect K=3..7: "
          + " ".join(f"{d:.2e}" for d in kd10), flush=True)

    S12 = SystemIso(12, rho)
    y12s = embed(S10, S12, y10)
    y12, h12 = lm_solve(S12, y12s, iters=200)
    kd12 = [S12.killing_defect(jnp.asarray(y12), K)[0] for K in range(3, 10)]
    print(f"N=12: |F| {h12[0]:.1e} -> {h12[-1]:.1e} in {len(h12) - 1} its; Killing defect K=3..9: "
          + " ".join(f"{d:.2e}" for d in kd12), flush=True)
    for K in (3, 5, 7):
        a, b = low_jets(S10, y10, K), low_jets(S12, y12, K)
        print(f"   relative change of the {K}-jet between the N=10 and N=12 solutions: {np.linalg.norm(a - b) / np.linalg.norm(a):.2e}")
    print(f"   distance of the 5-jet from the theta-pinch seed (relative): "
          f"{np.linalg.norm(low_jets(S12, y12, 5) - low_jets(S10, y0, 5)) / np.linalg.norm(low_jets(S10, y0, 5)):.2e}")

    # diagnostics on the N=12 jet
    A = S12.A
    B, psi, c = S12.unpack(jnp.asarray(y12))
    J = A.curl(B)
    b2 = A.dot(B, B)
    JB = A.dot(J, B)
    n9 = A.nd[9]
    print(f"   B(x0) = {[round(float(B[i][0]), 4) for i in range(3)]},  J.B at x0 = {float(JB[0]):.3e}, |J| at x0 = {float(jnp.sqrt(sum(J[i][0]**2 for i in range(3)))):.3e}")
    # curvature vector kappa = (b.grad) b at x0, b = B/|B|
    ib = A.inv(A.sqrt(b2))
    bh = [A.mul(B[i], ib) for i in range(3)]
    kap = [sum(A.mul(bh[j], A.d(bh[i], j)) for j in range(3)) for i in range(3)]
    print(f"   field-line curvature at x0: {float(jnp.sqrt(sum(k_[0]**2 for k_ in kap))):.3e}")
    # strict quasisymmetry: does the two-profile system hold with fitted C(p), D(p)?
    Sq = System(12, rho)
    yq = Sq.fit_c(jnp.concatenate([jnp.asarray(y12[: Sq.nyc]), jnp.zeros(Sq.npf)]))
    Fq = np.asarray(Sq.F_qs(yq))
    ne = Sq.ne
    deg_e = np.tile(A.deg[:ne], 5)
    print("   two-profile quasisymmetric system with fitted C(p), D(p): max residual by degree <= 5: %.2e, <= 9: %.2e"
          % (np.abs(Fq[deg_e <= 5]).max(), np.abs(Fq[deg_e <= 9]).max()))
