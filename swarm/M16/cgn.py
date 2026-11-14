"""M16: constrained Levenberg-Marquardt for the level-(L+1) conditions on Z_L (M15's structured solver, vacuum).
State: a stage-L solution X.  Objective c(X) = projection of the level-(L+1) residual onto the cokernel of the
level-(L+1) symbol (top level chosen optimally).  Step: dX in the gauge-orthogonal part of T Z_L (apolar metric)
minimising |c + D dX|^2 + mu |dX|^2; then Newton back onto Z_L (min-norm).  Monitors |c|, the strain of u at low
degrees (sig_d = |S_u|_d, d = 0..2; all -> 0 on the symmetric locus), cos(B, grad F), sin(grad F, grad G).
usage: cgn.py jet_L{L}.npy L its [tag]"""
import sys, time
import numpy as np
from vj import Stage
from cont import embed, scales, gauge_generators, newton, strain_norms, cosines, balance


def cond_and_D(S, Sn, X, rgap=1e-9):
    Xn = embed(S, X, Sn)
    F = Sn.residual(Xn); J = Sn.jacobian(Xn)
    cs, rs = scales(Sn)
    Js = (rs[:, None] * J) * cs[None, :]
    Fs = rs * F
    top_r = Sn.rowlev == S.L + 1; top_c = Sn.collev == S.L + 1
    U, s, Vt = np.linalg.svd(Js[np.ix_(top_r, top_c)])
    Q = U[:, int((s > 1e-12 * s[0]).sum()):]
    c = Q.T @ Fs[top_r]
    JL = Js[np.ix_(~top_r, ~top_c)]
    _, sL, VtL = np.linalg.svd(JL)
    T = VtL[int((sL > rgap * sL[0]).sum()):].T
    Gg = gauge_generators(S, X) / cs[~top_c][:, None]
    Gq, _ = np.linalg.qr(Gg)
    Tf = T - Gq @ (Gq.T @ T)
    uf, sf, _ = np.linalg.svd(Tf, full_matrices=False)
    Tfix = uf[:, sf > 1e-8 * sf[0]]
    D = Q.T @ Js[np.ix_(top_r, ~top_c)] @ Tfix
    return c, D, Tfix, cs[~top_c]


def run(X, L, its, tag, log=print):
    S, Sn = Stage(L), Stage(L + 1)
    mu = 1e-2
    t0 = time.time()
    c, D, Tfix, csl = cond_and_D(S, Sn, X)
    for it in range(its):
        sD = np.linalg.svd(D, compute_uv=False)
        sn = strain_norms(S, X)
        cc = cosines(S, X)
        log(f"[{tag}] it {it}: |c| {np.linalg.norm(c):.4e}  strain d0..2 {sn[0]:.2e} {sn[1]:.2e} {sn[2]:.2e}  "
            f"cos {cc[0]:+.2f} sin {cc[1]:.2f} {cc[2]:.2f}  D sv {sD[0]:.1e}..{sD[-3]:.1e},{sD[-2]:.1e},{sD[-1]:.1e}"
            f"  mu {mu:.0e} [{time.time() - t0:.0f}s]")
        Ud, sd, Vtd = np.linalg.svd(D, full_matrices=False)
        g = Ud.T @ c
        best = None
        for m in (mu / 10, mu, mu * 10):
            a = -Vtd.T @ (sd * g / (sd ** 2 + m * sd[0] ** 2))
            dX = csl * (Tfix @ a)                       # unscaled coordinates
            Y, ok, hist = newton(S, X + dX, maxit=8, tol=1e-12)
            if not ok:
                continue
            c2, D2, T2, _ = cond_and_D(S, Sn, Y)
            n2 = np.linalg.norm(c2)
            if best is None or n2 < best[0]:
                best = (n2, Y, c2, D2, T2, m)
        if best is None or best[0] >= np.linalg.norm(c):
            mu *= 100
            if mu > 1e4:
                log(f"[{tag}] stalled"); break
            continue
        _, X, c, D, Tfix, mu = best
        mu = max(mu / 3, 1e-8)
        np.save(f"swarm/M16/runs/{tag}_cgn_L{L}.npy", X)
    return X


if __name__ == "__main__":
    f, L, its = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    tag = sys.argv[4] if len(sys.argv) > 4 else "g"
    X = balance(Stage(L), np.load(f))
    run(X, L, its, tag, log=lambda s: print(s, flush=True))
