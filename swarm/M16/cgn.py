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


def gnorm(S, X):
    """gauge normalisation for the two scalings: |B(0)| = 1 (chi -> chi/b, u -> u b), then |X_2| = 1"""
    chi, u = S.fields(X)
    b = np.linalg.norm([S.R.d(chi, k)[0] for k in range(3)])
    X = S.pack(chi / b, [c * b for c in u])
    return balance(S, X)


def cond_and_D(S, Sn, X, rgap=1e-13):
    Xn = embed(S, X, Sn)
    F = Sn.residual(Xn); J = Sn.jacobian(Xn)
    cs, rs = scales(Sn)
    Js = (rs[:, None] * J) * cs[None, :]
    Fs = rs * F
    top_r = Sn.rowlev == S.L + 1; top_c = Sn.collev == S.L + 1
    U, s, Vt = np.linalg.svd(Js[np.ix_(top_r, top_c)])
    Q = U[:, int((s > 1e-12 * s[0]).sum()):]
    c = Q.T @ Fs[top_r] / np.linalg.norm(Fs[top_r])
    JL = Js[np.ix_(~top_r, ~top_c)]
    _, sL, VtL = np.linalg.svd(JL)
    T = VtL[int((sL > rgap * sL[0]).sum()):].T
    Gg = gauge_generators(S, X) / cs[~top_c][:, None]
    Gp = T @ (T.T @ Gg)                                   # gauge generators projected onto T Z_L
    Gq, _ = np.linalg.qr(Gp)
    Tf = T - Gq @ (Gq.T @ T)
    uf, sf, _ = np.linalg.svd(Tf, full_matrices=False)
    Tfix = uf[:, :T.shape[1] - Gg.shape[1]]
    nF = np.linalg.norm(Fs[top_r])
    dF = Js[np.ix_(top_r, ~top_c)] @ Tfix                 # derivative of the level-(L+1) inhomogeneity
    D = (Q.T @ dF) / nF - np.outer(c, Fs[top_r] @ dF) / nF ** 2   # exact derivative of c_rel = Q^T F / |F|
    return c, D, Tfix, cs[~top_c]


def sigma(S, X):
    """|S_u(0)| / |grad u(0)|: 0 iff grad u(0) is antisymmetric (Killing at first order); gauge invariant"""
    chi, u = S.fields(X)
    R = S.R
    G = np.array([[R.d(u[i], j)[0] for j in range(3)] for i in range(3)])
    return np.linalg.norm(G + G.T) / 2 / np.linalg.norm(G)


def with_sigma(S, X, c, D, Tfix, csl, sig0, w):
    """append the row w (sigma - sig0) and its gradient along Tfix (finite differences)"""
    if sig0 is None:
        return c, D
    s0 = sigma(S, X)
    h = 1e-7
    g = np.array([(sigma(S, X + h * csl * Tfix[:, k]) - sigma(S, X - h * csl * Tfix[:, k])) / (2 * h)
                  for k in range(Tfix.shape[1])])
    return np.concatenate([c, [w * (s0 - sig0)]]), np.vstack([D, w * g[None, :]])


def run(X, L, its, tag, log=print, sig0=None, w=10.0):
    S, Sn = Stage(L), Stage(L + 1)
    mu = 1e-2
    t0 = time.time()
    X = gnorm(S, X)
    c, D, Tfix, csl = cond_and_D(S, Sn, X)
    c, D = with_sigma(S, X, c, D, Tfix, csl, sig0, w)
    for it in range(its):
        sD = np.linalg.svd(D, compute_uv=False)
        sn = strain_norms(S, X)
        cc = cosines(S, X)
        log(f"[{tag}] it {it}: |c|rel {np.linalg.norm(c[:len(c) - (sig0 is not None)]):.4e} sigma {sigma(S, X):.4f}  strain d0..2 {sn[0]:.2e} {sn[1]:.2e} {sn[2]:.2e}  "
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
            c2, D2 = with_sigma(S, Y, c2, D2, T2, csl, sig0, w)
            n2 = np.linalg.norm(c2)
            if best is None or n2 < best[0]:
                best = (n2, Y, c2, D2, T2, m)
        if best is None or best[0] >= np.linalg.norm(c):
            mu *= 100
            if mu > 1e4:
                log(f"[{tag}] stalled"); break
            continue
        _, X, c, D, Tfix, mu = best
        X = gnorm(S, X)
        c, D, Tfix, _ = cond_and_D(S, Sn, X)
        c, D = with_sigma(S, X, c, D, Tfix, csl, sig0, w)
        mu = max(mu / 3, 1e-8)
        np.save(f"swarm/M16/runs/{tag}_cgn_L{L}.npy", X)
    return X


if __name__ == "__main__":
    f, L, its = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    tag = sys.argv[4] if len(sys.argv) > 4 else "g"
    sig0 = float(sys.argv[5]) if len(sys.argv) > 5 else None
    X = gnorm(Stage(L), np.load(f))
    run(X, L, its, tag, log=lambda s: print(s, flush=True), sig0=sig0)
