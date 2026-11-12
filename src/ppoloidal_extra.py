"""Identify the single extra first-order quasisymmetric deformation found at a purely poloidal
axisymmetric seed (I = 0, J.B = 0), cf. ppoloidal.py.

 1. Does it keep J.B = 0?  (counts of 'MHS with J.B = 0' with and without a Killing symmetry)
 2. Its dependence on the toroidal angle: eigenvalue nu of L_{k0} on the quotient
    (QS tangent space)/(symmetric tangent space); nu = 0 with a Jordan block means secular in phi.

Run:  .venv/bin/python src/ppoloidal_extra.py [N]
"""
import sys
import numpy as np
import jax
import jax.numpy as jnp
from pjets import System
from prigidity import kernel, proj_rank


def orth(M, tol=1e-9):
    U, s, _ = np.linalg.svd(M, full_matrices=False)
    return U[:, s > tol * s[0]]


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    x0, rho = (1.05, 0.31, 0.17), 0.35
    S = System(N, rho)
    A = S.A
    y0 = S.seed_axisym(x0, 1.3, 0.0, -0.45, 0.11, 0.0)
    kv0 = jnp.asarray([-x0[1], x0[0], 0.0, 0.0, 0.0, 1.0])

    # --- 1. zero-parallel-current equilibria with / without Killing symmetry
    def residual_jb(y):
        B, psi, c = S.unpack(y)
        return jnp.concatenate([S.residual_mhs(y), A.dot(A.curl(B), B)[: S.ne]])
    Jj = np.asarray(jax.jacfwd(residual_jb)(y0))[:, : S.nyc]
    Ky, Kk = (np.asarray(a) for a in S.J_kill(y0, kv0))
    Zj = kernel(Jj)[0]
    Zjs = kernel(np.block([[Jj, np.zeros((Jj.shape[0], 6))], [Ky[:, : S.nyc], Kk]]))[0][: S.nyc]
    Ks = list(range(2, N - 2))
    print("K                      :", Ks)
    print("MHS with J.B=0         :", [proj_rank(Zj, S.jet_mask(K)[: S.nyc])[0] for K in Ks])
    print("  ... and Killing      :", [proj_rank(Zjs, S.jet_mask(K)[: S.nyc])[0] for K in Ks])

    # --- 2. the extra direction of the full quasisymmetric system and L_k0 on the quotient
    Jq = np.asarray(S.J_qs(y0))
    Zq, _, _, dq = kernel(Jq)
    Zs, _, _, ds = kernel(np.block([[Jq, np.zeros((Jq.shape[0], 6))], [Ky, Kk]]))
    Tq = Zq                                              # coordinates scaled by dq
    Ts = (Zs * ds[:, None])[: S.ny] / dq[:, None]
    K = 5
    m = S.jet_mask(K)
    Sb = orth(Ts[m])
    R = Tq[m] - Sb @ (Sb.T @ Tq[m])
    U, sv, Vt = np.linalg.svd(R, full_matrices=False)
    print(f"complement singular values at K={K}: {sv[:3]}  -> extra directions: {int(np.sum(sv > 1e-6))}")
    v = Tq @ Vt[0]                                        # full tangent vector, scaled coordinates
    vphys = v * dq
    # how much of it is in B and in psi at low order (after removing the symmetric part)?
    r = R @ Vt[0]
    lab = np.concatenate([np.full(int(np.sum(A.deg <= K)), i) for i in range(3)] + [np.full(int(np.sum(A.deg[1:] <= K)), 3)])
    print("share of the extra direction (mod symmetric) in Bx, By, Bz, psi:",
          [round(float(np.linalg.norm(r[lab == i]) / np.linalg.norm(r)), 3) for i in range(4)])
    # Lie derivative along k0, acting on physical jets; equation packing -> y packing
    L = np.asarray(S.J_kill(jnp.zeros(S.ny), kv0)[0])
    w = L @ vphys
    Kp = K - 1
    nk = A.nd[Kp]
    w_y = np.concatenate([w[i * S.ne: i * S.ne + nk] for i in range(3)] + [w[3 * S.ne + 1: 3 * S.ne + nk]])
    rows = np.concatenate([np.arange(nk) + i * S.n for i in range(3)] + [3 * S.n + np.arange(nk - 1)])
    scale = dq[rows]
    basis = np.concatenate([(v[rows])[:, None], Ts[rows]], axis=1)
    coef, *_ = np.linalg.lstsq(basis, w_y / scale, rcond=None)
    fit = basis @ coef
    print(f"L_k0(extra) = nu * extra + symmetric:  nu = {coef[0]:+.4e},  relative residual of the fit "
          f"{np.linalg.norm(w_y / scale - fit) / np.linalg.norm(w_y / scale):.1e},  "
          f"|L_k0(extra)| / |extra| = {np.linalg.norm(w_y / scale) / np.linalg.norm(v[rows]):.2e}")

    # --- 3. which symmetric deformation is s = L_k0(extra)?  Fit against explicit candidates.
    B0, psi0, c0 = S.unpack(y0)
    X, Y, Z = (A.var(ax, x0[ax]) for ax in range(3))
    inv_s = A.inv(A.mul(X, X) + A.mul(Y, Y))
    zero = A.const(0.0)

    def jets(Bv, ps):
        return np.concatenate([np.asarray(Bv[i])[:nk] for i in range(3)] + [np.asarray(ps)[1:nk]])

    xg = lambda f: A.mul(X, A.d(f, 0)) + A.mul(Y, A.d(f, 1)) + A.mul(Z, A.d(f, 2))      # (x . grad) f
    cands = {
        "toroidal vacuum field  dB = grad(phi)": jets([-A.mul(Y, inv_s), A.mul(X, inv_s), zero], zero),
        "translation along z": jets([A.d(B0[i], 2) for i in range(3)], A.d(psi0, 2)),
        "dilation (x.grad)": jets([xg(B0[i]) for i in range(3)], xg(psi0)),
        "field scaling (B, 2 psi)": jets(B0, 2 * psi0),
        "constant shift of psi's label along (x.grad): psi only": jets([zero, zero, zero], xg(psi0)),
    }
    sK = w_y - coef[0] * (v[rows] * scale)                # s in physical K'-jet coordinates
    names = list(cands)
    Cm = np.stack([cands[n] for n in names], axis=1) / scale[:, None]
    co, *_ = np.linalg.lstsq(Cm, sK / scale, rcond=None)
    print("fit of s = L_k0(extra) by explicit symmetric deformations: relative residual %.1e" % (
        np.linalg.norm(Cm @ co - sK / scale) / np.linalg.norm(sK / scale)))
    for n, cc in zip(names, co):
        print(f"   {cc:+.4e}  x  {n}")

    # --- 4. toroidal structure of s itself: axisymmetric (L s = 0) or an n = 1 rigid mode (L^2 s = -s)?
    def lie_low(vec_phys, Kq):
        """K-jet (y packing, physical) of the Lie derivative along k0 of a full physical tangent vector."""
        ww = L @ vec_phys
        nq = A.nd[Kq]
        return np.concatenate([ww[i * S.ne: i * S.ne + nq] for i in range(3)] + [ww[3 * S.ne + 1: 3 * S.ne + nq]]), nq

    s_full = (Ts @ coef[1:]) * dq                      # physical, valid as a kernel vector to high degree
    Ls, nq = lie_low(s_full, Kp - 1)
    rows2 = np.concatenate([np.arange(nq) + i * S.n for i in range(3)] + [3 * S.n + np.arange(nq - 1)])
    sc2 = dq[rows2]
    print("|L s| / |s| (scaled 3-jets) = %.3e" % (np.linalg.norm(Ls / sc2) / np.linalg.norm(s_full[rows2] / sc2)))
    # second application needs L s as a full vector: express L s in the symmetric tangent space first
    cf, *_ = np.linalg.lstsq(Ts[rows2], Ls / sc2, rcond=None)
    print("   L s lies in the symmetric tangent space: residual %.1e" % (
        np.linalg.norm(Ts[rows2] @ cf - Ls / sc2) / max(np.linalg.norm(Ls / sc2), 1e-300)))
    Ls_full = (Ts @ cf) * dq
    LLs, nq3 = lie_low(Ls_full, Kp - 2)
    rows3 = np.concatenate([np.arange(nq3) + i * S.n for i in range(3)] + [3 * S.n + np.arange(nq3 - 1)])
    sc3 = dq[rows3]
    a_ = LLs / sc3
    b_ = s_full[rows3] / sc3
    lam2 = float(a_ @ b_ / (b_ @ b_))
    print("   L^2 s = %.4f * s  (relative residual %.1e);  -1 means an n=1 mode" % (lam2, np.linalg.norm(a_ - lam2 * b_) / np.linalg.norm(a_)))

    # --- 5. s is only defined modulo L(T_s) (the extra direction is defined modulo symmetric ones):
    #        fit s by explicit candidates plus L(T_s).
    LT = np.stack([lie_low(Ts[:, j] * dq, Kp)[0] for j in range(Ts.shape[1])], axis=1) / scale[:, None]
    LT = orth(LT, 1e-10)
    for subset in (names, names[:1], names[1:]):
        Cs = np.stack([cands[n] for n in subset], axis=1) / scale[:, None]
        Mfit = np.concatenate([Cs, LT], axis=1)
        co, *_ = np.linalg.lstsq(Mfit, sK / scale, rcond=None)
        res = np.linalg.norm(Mfit @ co - sK / scale) / np.linalg.norm(sK / scale)
        print(f"fit of s modulo L(T_s) using {len(subset)} candidate(s) [{subset[0][:28]}...]: residual {res:.1e}; "
              f"coefficients {np.round(co[:len(subset)], 5)}")
    co0, *_ = np.linalg.lstsq(LT, sK / scale, rcond=None)
    print("fit of s by L(T_s) alone: residual %.1e" % (np.linalg.norm(LT @ co0 - sK / scale) / np.linalg.norm(sK / scale)))
