"""M302 NOTES section 4 (exploratory, numerical): linearized volume condition at one torus for shape-flow modes.

Planar lines, gauge without in-plane xi^sig, base = rigid ellipse profile (p = 0, omega0 = 1). Volume condition
(NOTES section 4):  Om h th_tau = -h_s l1(Y) + h_tau m(Y),  l1, m affine.
Base data: l1_0 = a0 + a.Y, m_0 = b0 + b.Y, Om (random); h_s is then defined by the base condition.
A sigma-periodic shape change at linear order is an eigenmode phi of L (imaginary eigenvalue); it is compatible with
the volume condition iff
    Om h phi_tau + (h_s grad l1_0 - h_tau grad m_0) . dY[phi] = -h_s dl1(Y) + h_tau dm(Y) + (-h_s grad l1_0 + h_tau grad m_0) . c
for complex affine dl1, dm and a constant c, with dY[phi] = int_0^tau h n phi. We report the least-squares residual
(relative). Numerical probe only (float64, Fourier collocation, random base data): not a result.
"""
import numpy as np
import importlib.util
import os

spec = importlib.util.spec_from_file_location("shapeflow", os.path.join(os.path.dirname(__file__), "shapeflow.py"))

# re-implement the pieces needed (avoid running shapeflow's prints)


def fourier_diff(N, T):
    k = np.fft.fftfreq(N, d=1.0/N)*2*np.pi/T
    k[N//2] = 0.0
    F = np.fft.fft(np.eye(N), axis=0)
    return np.real(np.fft.ifft(1j*k[:, None]*F, axis=0)), k


def profile(a, b, N):
    M = 40000
    t = np.linspace(0, 2*np.pi, M, endpoint=False)
    xt, yt = -a*np.sin(t), b*np.cos(t)
    sp_ = np.hypot(xt, yt)
    H = (a*np.cos(t))*(yt/sp_) - (b*np.sin(t))*(xt/sp_)
    dtau_dt = sp_/H
    dt = t[1] - t[0]
    tau_t = np.concatenate([[0], np.cumsum(0.5*(dtau_dt[1:] + dtau_dt[:-1]))*dt])
    T0 = tau_t[-1] + 0.5*(dtau_dt[-1] + dtau_dt[0])*dt
    tau = np.linspace(0, T0, N, endpoint=False)
    tt = np.interp(tau, tau_t, t)
    Y = np.stack([a*np.cos(tt), b*np.sin(tt)])
    xt, yt = -a*np.sin(tt), b*np.cos(tt)
    sp_ = np.hypot(xt, yt)
    T = np.stack([xt/sp_, yt/sp_])
    n = np.stack([-T[1], T[0]])
    h = Y[0]*T[1] - Y[1]*T[0]
    u0 = h*a*b/sp_**3
    return tau, T0, Y, T, n, h, u0


def cumint(f, k, T0):
    """periodic part of the antiderivative (requires zero mean) plus the linear part"""
    m = f.mean()
    F = np.fft.fft(f - m)
    G = np.where(k != 0, F/(1j*np.where(k != 0, k, 1)), 0)
    g = np.fft.ifft(G)
    return g - g[0], m


rng = np.random.default_rng(302)
N = 160
for (a_, b_) in [(1.0, 0.8), (1.0, 0.6)]:
    tau, T0, Y, T, n, h, u0 = profile(a_, b_, N)
    D, k = fourier_diff(N, T0)
    h_t = D @ h
    c = h_t/u0**2
    L = D - np.diag(1/h) @ D @ np.diag(c) @ D
    w, V = np.linalg.eig(L)
    lam0 = 2*np.pi/T0
    sel = [i for i in range(N) if abs(w[i].real) < 1e-6*lam0 and 1e-3*lam0 < w[i].imag < 6*lam0]
    sel.sort(key=lambda i: w[i].imag)
    print("ellipse %.2f x %.2f, T0 = %.5f, modes (Im/(2pi/T0)):" % (a_, b_, T0),
          " ".join("%.4f" % (w[i].imag/lam0) for i in sel))
    worst_best = []
    for trial in range(6):
        a0 = 3.0 + rng.normal()*0.3
        av = rng.normal(size=2)
        b0 = rng.normal()
        bv = rng.normal(size=2)
        Om = rng.normal() + 2.0
        l1 = a0 + av @ Y
        m0 = b0 + bv @ Y
        h_s = (h_t*m0 - Om*h*u0)/l1
        base_res = np.max(np.abs(Om*h*u0 + h_s*l1 - h_t*m0))
        res_modes = []
        for i in sel:
            phi = V[:, i]
            f1 = h*n[0]*phi
            f2 = h*n[1]*phi
            d1, m1 = cumint(f1, k, T0)
            d2, m2 = cumint(f2, k, T0)
            closes = abs(m1) + abs(m2)
            dY = np.stack([d1, d2])
            lhs = Om*h*(D @ phi) + (h_s*av[0] - h_t*bv[0])*dY[0] + (h_s*av[1] - h_t*bv[1])*dY[1]
            cols = [-h_s, -h_s*Y[0], -h_s*Y[1], h_t, h_t*Y[0], h_t*Y[1],
                    -h_s*av[0] + h_t*bv[0], -h_s*av[1] + h_t*bv[1]]
            A = np.stack(cols, axis=1).astype(complex)
            coef, *_ = np.linalg.lstsq(A, lhs, rcond=None)
            rel = np.linalg.norm(A @ coef - lhs)/np.linalg.norm(lhs)
            res_modes.append((w[i].imag/lam0, rel, closes/np.linalg.norm(phi)))
        print("   trial %d (base residual %.1e): " % (trial, base_res) +
              "; ".join("mode %.3f: rel.res %.2e, closure defect %.1e" % r for r in res_modes))
        worst_best.append(min(r[1] for r in res_modes))
    print("   smallest relative residual over modes and trials: %.3e" % min(worst_best))


# ---- minimize the residual over the base data (scale-invariant: 6 effective parameters) ----
from scipy.optimize import minimize


def residual(params, mode_vec, Y, n, h, h_t, u0, D, k, T0):
    a0, a1, a2, b0, b1, b2, Om = params
    av, bv = np.array([a1, a2]), np.array([b1, b2])
    l1 = a0 + av @ Y
    if np.min(np.abs(l1)) < 1e-3*np.max(np.abs(l1)):
        return 1.0
    m0 = b0 + bv @ Y
    h_s = (h_t*m0 - Om*h*u0)/l1
    phi = mode_vec
    d1, _ = cumint(h*n[0]*phi, k, T0)
    d2, _ = cumint(h*n[1]*phi, k, T0)
    lhs = Om*h*(D @ phi) + (h_s*av[0] - h_t*bv[0])*d1 + (h_s*av[1] - h_t*bv[1])*d2
    cols = [-h_s, -h_s*Y[0], -h_s*Y[1], h_t, h_t*Y[0], h_t*Y[1], -h_s*av[0] + h_t*bv[0], -h_s*av[1] + h_t*bv[1]]
    A = np.stack(cols, axis=1).astype(complex)
    coef, *_ = np.linalg.lstsq(A, lhs, rcond=None)
    return np.linalg.norm(A @ coef - lhs)/np.linalg.norm(lhs)


print("minimization over base data (closed modes only; 12 random starts, Nelder-Mead):")
for (a_, b_) in [(1.0, 0.8), (1.0, 0.6)]:
    tau, T0, Y, T, n, h, u0 = profile(a_, b_, N)
    D, k = fourier_diff(N, T0)
    h_t = D @ h
    c = h_t/u0**2
    L = D - np.diag(1/h) @ D @ np.diag(c) @ D
    w, V = np.linalg.eig(L)
    lam0 = 2*np.pi/T0
    sel = [i for i in range(N) if abs(w[i].real) < 1e-6*lam0 and 1e-3*lam0 < w[i].imag < 6*lam0]
    sel.sort(key=lambda i: w[i].imag)
    for i in sel:
        phi = V[:, i]
        _, m1 = cumint(h*n[0]*phi, k, T0)
        _, m2 = cumint(h*n[1]*phi, k, T0)
        if abs(m1) + abs(m2) > 1e-8*np.linalg.norm(phi):
            print("   ellipse %.2f x %.2f mode %.4f: skipped (does not close: defect %.1e)"
                  % (a_, b_, w[i].imag/lam0, abs(m1) + abs(m2)))
            continue
        best = 1.0
        for start in range(12):
            x0 = np.concatenate([[3.0], rng.normal(size=2), rng.normal(size=3), [rng.normal() + 2.0]])
            r = minimize(residual, x0, args=(phi, Y, n, h, h_t, u0, D, k, T0), method='Nelder-Mead',
                         options={'maxiter': 4000, 'xatol': 1e-8, 'fatol': 1e-10})
            best = min(best, r.fun)
        print("   ellipse %.2f x %.2f mode %.4f: min relative residual over base data = %.3e"
              % (a_, b_, w[i].imag/lam0, best))
