"""Class (b) probe: is there a NON-isodynamic quasisymmetric equilibrium jet near the sheared theta-pinch?

Seed (report Sec. "sheared theta-pinch"): B = f(x,w) (0, sin a, cos a), a = k x, w = y cos a - z sin a,
p = p0 - f^2/2.  Exact, isodynamic, no Euclidean symmetry.  Any solution jet-close to it is non-symmetric,
so a nearby solution with grad|B|^2 x grad p != 0 would be a LOCAL counterexample to rigidity.

Test: freeze the 1-jet of (B, psi) at x0 after adding a symmetric traceless S to grad B(x0) with
S B = |B| (d1 tau + d2 e)  (tau = unit B x grad psi): then grad b . tau != 0 (non-isodynamic) and B.grad b != 0.
Levenberg-Marquardt (minimum norm) on the prolonged system of degree N for the remaining coefficients.

Run: swarm/sw run P1 swarm/P1/pinch_deform.py N d1 d2 [iters] [c0]
Float64 numerics: evidence only.
"""
import sys, time, os
import numpy as np
import jax
jax.config.update("jax_enable_x64", True)
import jax.numpy as jnp
from pjets import System
from prigidity import equilibrate, kernel, proj_rank
from pscrew import isodynamic_defect


def trig(A, d, N):
    """sin(d), cos(d) for a series d without constant term."""
    fs = [0.0] * (N + 1); fc = [0.0] * (N + 1)
    fact = 1.0
    for j in range(N + 1):
        if j: fact *= j
        if j % 2: fs[j] = (-1) ** ((j - 1) // 2) / fact
        else: fc[j] = (-1) ** (j // 2) / fact
    return A.poly(fs, d), A.poly(fc, d)


def pinch(S, x0, k, c0=0.0):
    A, N = S.A, S.N
    X, Y, Z = (A.var(ax, x0[ax]) for ax in range(3))
    a0 = k * x0[0]
    d = k * (X - A.const(x0[0]))
    sd, cd = trig(A, d, N)
    sa = np.sin(a0) * cd + np.cos(a0) * sd
    ca = np.cos(a0) * cd - np.sin(a0) * sd
    w = A.mul(Y, ca) - A.mul(Z, sa)
    X2, w2 = A.mul(X, X), A.mul(w, w)
    ft = os.environ.get('PINCH_F', 'generic')
    if ft == 'generic':
        f = A.const(1.0) - 0.3 * X2 - 0.5 * w2 + 0.1 * A.mul(X2, X) + 0.07 * A.mul(X, w2) + 0.05 * A.mul(X2, w)
    elif ft == 'ellipse':            # quadratic f: similar concentric ellipses (special: f = F(A), Laplace A = const)
        f = A.const(1.0) - 0.3 * X2 - 0.5 * w2
    elif ft == 'circle':
        f = A.const(1.0) - 0.4 * X2 - 0.4 * w2
    elif ft == 'ellipse4':           # function of the same quadratic form, not quadratic
        q = 0.3 * X2 + 0.5 * w2
        f = A.const(1.0) - q + 0.35 * A.mul(q, q)
    B = [A.const(0.0), A.mul(f, sa), A.mul(f, ca)]
    f2 = A.mul(f, f)
    psi = (-0.5 * f2).at[0].set(0.0)
    y = np.array(S.pack(B, psi, jnp.zeros(S.npf)))
    if c0 == 0.0:
        return np.array(S.fit_c(jnp.asarray(y))), float(f2[0])
    # C = c0, D = -k - c0/b(psi), b = b0 - 2 psi
    b0 = float(f2[0])
    cC = np.zeros(N + 1); cC[0] = c0
    cD = np.array([-(c0 / b0) * (2.0 / b0) ** j for j in range(N + 1)]); cD[0] -= k
    y[S.nyc:] = np.concatenate([cC, cD])
    return y, b0


def lm(S, y, frozen, iters, lam=1e-2, tol=1e-13):
    y = np.asarray(y, dtype=float).copy()
    free = ~frozen
    F = np.asarray(S.F_qs(jnp.asarray(y)))
    _, dc = equilibrate(np.asarray(S.J_qs(jnp.asarray(y)))[:, free])
    hist = [np.linalg.norm(F)]
    for it in range(iters):
        if hist[-1] < tol:
            break
        J = np.asarray(S.J_qs(jnp.asarray(y)))[:, free] * dc[None, :]
        JJt = J @ J.T
        scale = np.trace(JJt) / len(F)
        ok = False
        for _ in range(14):
            step = np.zeros_like(y)
            step[free] = -dc * (J.T @ np.linalg.solve(JJt + lam * scale * np.eye(len(F)), F))
            Fn = np.asarray(S.F_qs(jnp.asarray(y + step)))
            if np.linalg.norm(Fn) < hist[-1]:
                y, F = y + step, Fn
                lam = max(lam / 4, 1e-14)
                ok = True
                break
            lam *= 6
        if not ok:
            break
        hist.append(np.linalg.norm(F))
    return y, hist


def gn_svd(S, y, frozen, iters=40, rtol=1e-9, tol=1e-13):
    """Gauss-Newton with truncated-SVD pseudo-inverse and backtracking (for LM stalls on tiny singular values)."""
    y = np.asarray(y, dtype=float).copy()
    free = ~frozen
    F = np.asarray(S.F_qs(jnp.asarray(y)))
    hist = [np.linalg.norm(F)]
    smin = None
    for it in range(iters):
        if hist[-1] < tol:
            break
        J = np.asarray(S.J_qs(jnp.asarray(y)))[:, free]
        _, dc = equilibrate(J)
        U, s, Vt = np.linalg.svd(J * dc[None, :], full_matrices=False)
        r = int(np.sum(s > rtol * s[0])); smin = s[r - 1] / s[0]
        full = np.zeros_like(y)
        full[free] = -dc * (Vt[:r].T @ ((U[:, :r].T @ F) / s[:r]))
        t, ok = 1.0, False
        for _ in range(12):
            Fn = np.asarray(S.F_qs(jnp.asarray(y + t * full)))
            if np.linalg.norm(Fn) < hist[-1]:
                y, F, ok = y + t * full, Fn, True
                break
            t /= 3
        if not ok:
            break
        hist.append(np.linalg.norm(F))
    return y, hist, smin


if __name__ == "__main__":
    N = int(sys.argv[1]); d1 = float(sys.argv[2]); d2 = float(sys.argv[3])
    iters = int(sys.argv[4]) if len(sys.argv) > 4 else 300
    c0 = float(sys.argv[5]) if len(sys.argv) > 5 else 0.0
    x0, rho, k = (0.4, 0.25, 0.1), 0.3, float(os.environ.get('PINCH_K', '0.8'))
    S = System(N, rho)
    A = S.A
    y0, b0 = pinch(S, x0, k, c0)
    F0 = np.linalg.norm(np.asarray(S.F_qs(jnp.asarray(y0))))
    kd0 = [S.killing_defect(jnp.asarray(y0), K)[0] for K in (3, 5)]
    print(f"N={N} seed: |F|={F0:.1e} Killing defect K=3,5: {kd0[0]:.1e} {kd0[1]:.1e} isodyn {isodynamic_defect(S, y0, 4):.1e} c0={c0}")
    n = S.n
    # 1-jet data at x0
    B0 = np.array([y0[i * n] for i in range(3)])
    idx1 = [A.index[(1, 0, 0)], A.index[(0, 1, 0)], A.index[(0, 0, 1)]]
    gpsi = np.array([y0[3 * n + j - 1] for j in idx1]) / rho
    e = B0 / np.linalg.norm(B0)
    nn = gpsi / np.linalg.norm(gpsi)
    tau = np.cross(e, nn); tau /= np.linalg.norm(tau)
    Sm = d1 * (np.outer(e, tau) + np.outer(tau, e)) + d2 * (np.outer(e, e) - 0.5 * (np.outer(tau, tau) + np.outer(nn, nn)))
    ys = y0.copy()
    for i in range(3):
        for j in range(3):
            ys[i * n + idx1[j]] += rho * Sm[i, j]          # d_j B_i += S_ij
    frozen = (S.degy <= 1)
    if d1 == 0 and d2 == 0:
        # linear count at the seed: first-order deformations and the non-isodynamic functional
        Zq, rq, gq, dq = kernel(np.asarray(S.J_qs(jnp.asarray(y0))))
        dims = [proj_rank(Zq, S.jet_mask(K))[0] for K in range(1, min(N, 8))]
        # functional: delta of (grad b x grad psi)(x0) . e  (non-isodynamic at first order)
        def fun(y):
            B, psi, c = S.unpack(y)
            g2 = A.grad(A.dot(B, B)); gp = A.grad(psi)
            cr = A.cross(g2, gp)
            return jnp.stack([cr[i][0] for i in range(3)])
        G = np.asarray(jax.jacfwd(fun)(jnp.asarray(y0)))
        v = G @ (Zq * dq[:, None])
        print(f"   d_QS(K), K=1..: {dims}; kernel dim {Zq.shape[1]}, gap {gq[0]:.1e}/{gq[1]:.1e}; "
              f"sv of non-isodynamic functional on kernel: {np.linalg.svd(v, compute_uv=False)}")
        sys.exit()
    t0 = time.time()
    y, hist = lm(S, ys, frozen, iters)
    if hist[-1] > 1e-13:
        y, h2, smin = gn_svd(S, y, frozen)
        print(f"   GN-SVD phase: {len(h2) - 1} its, |F| {h2[0]:.2e} -> {h2[-1]:.2e}, smallest kept sv/smax {smin:.1e}")
        hist = hist + h2[1:]
    kd = [S.killing_defect(jnp.asarray(y), K)[0] for K in (3, 5, N - 3)]
    low = S.degy <= 3
    print(f"   d1={d1} d2={d2}: LM {len(hist) - 1} its, |F| {hist[0]:.2e} -> {hist[-1]:.2e} ({time.time() - t0:.0f} s); "
          f"Killing defect K=3,5,{N - 3}: " + " ".join(f"{d:.1e}" for d in kd)
          + f"; isodyn defect {isodynamic_defect(S, y, 4):.1e}; moved(3-jet) {np.linalg.norm((y - ys)[low]):.2e}"
          f" C0={y[S.nyc]:.3f} D0={y[S.nyc + N + 1]:.3f}", flush=True)
    if len(hist) > 6:
        print("   last |F|:", " ".join(f"{h:.1e}" for h in hist[-5:]))
    np.save(f"swarm/P1/pinch_N{N}_d{d1}_{d2}.npy", y)
