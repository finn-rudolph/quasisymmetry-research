"""M302 NOTES section 4 (exploratory, numerical): refine the single-torus linear volume test of shapevol.py.

Same set-up as shapevol.py (planar lines, gauge without in-plane xi^sig, rigid ellipse base, p = 0, omega0 = 1).
Base data l1_0 = 1 + a.Y (normalized: the relative residual is scale invariant), m_0 = b0 + b.Y, Om.
l1_0 must not vanish on the ellipse: a = tanh(rho) (cos t / A, sin t / B), so max |a.Y| = tanh(rho) < 1.
For each closed shape-flow mode phi (L phi = i nu phi) we minimize the relative least-squares residual of
    Om h phi_tau + (h_s grad l1_0 - h_tau grad m_0) . dY[phi] in span{h_s Aff(Y), h_tau Aff(Y), (h_tau grad m_0 - h_s grad l1_0) . c}
over the 6 base parameters (rho, t, b0, b1, b2, Om) with Gauss-Newton (scipy least_squares, variable projection),
and report where the minimizer goes (rho -> infinity means l1_0 develops a zero on the line: degenerate limit).
Also: check T0 = pi (A^2 + B^2)/(A B) and that the non-closing mode has nu = omega0 = 1 (resonance, NOTES 4).
Numerical probe only (float64, Fourier collocation): not a result.
"""
import numpy as np
from scipy.optimize import least_squares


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


def cumint(f, k):
    m = f.mean()
    F = np.fft.fft(f - m)
    G = np.where(k != 0, F/(1j*np.where(k != 0, k, 1)), 0)
    g = np.fft.ifft(G)
    return g - g[0], m


def setup(A_, B_, N):
    tau, T0, Y, T, n, h, u0 = profile(A_, B_, N)
    D, k = fourier_diff(N, T0)
    h_t = D @ h
    L = D - np.diag(1/h) @ D @ np.diag(h_t/u0**2) @ D
    w, V = np.linalg.eig(L)
    return dict(T0=T0, Y=Y, n=n, h=h, u0=u0, D=D, k=k, h_t=h_t, w=w, V=V)


def unpack(p, A_, B_):
    rho, t, b0, b1, b2, Om = p
    q = np.tanh(rho)
    return np.array([q*np.cos(t)/A_, q*np.sin(t)/B_]), b0, np.array([b1, b2]), Om, q


def resvec(p, phi, S, A_, B_):
    av, b0, bv, Om, q = unpack(p, A_, B_)
    Y, n, h, u0, D, k, h_t = S['Y'], S['n'], S['h'], S['u0'], S['D'], S['k'], S['h_t']
    l1 = 1.0 + av @ Y
    m0 = b0 + bv @ Y
    h_s = (h_t*m0 - Om*h*u0)/l1
    d1, _ = cumint(h*n[0]*phi, k)
    d2, _ = cumint(h*n[1]*phi, k)
    lhs = Om*h*(D @ phi) + (h_s*av[0] - h_t*bv[0])*d1 + (h_s*av[1] - h_t*bv[1])*d2
    cols = [-h_s, -h_s*Y[0], -h_s*Y[1], h_t, h_t*Y[0], h_t*Y[1], -h_s*av[0] + h_t*bv[0], -h_s*av[1] + h_t*bv[1]]
    Amat = np.stack(cols, axis=1).astype(complex)
    Q, _ = np.linalg.qr(Amat)
    r = lhs - Q @ (Q.conj().T @ lhs)
    r = r/np.linalg.norm(lhs)
    return np.concatenate([r.real, r.imag])


rng = np.random.default_rng(3021)
for (A_, B_) in [(1.0, 0.8), (1.0, 0.6)]:
    N = 160
    S = setup(A_, B_, N)
    T0 = S['T0']
    print("ellipse %.2f x %.2f: T0 = %.8f, pi(A^2+B^2)/(AB) = %.8f" % (A_, B_, T0, np.pi*(A_**2 + B_**2)/(A_*B_)))
    w, V = S['w'], S['V']
    sel = [i for i in range(N) if abs(w[i].real) < 1e-6 and 1e-3 < w[i].imag < 6*2*np.pi/T0]
    sel.sort(key=lambda i: w[i].imag)
    for i in sel:
        nu = w[i].imag
        phi = V[:, i]
        _, m1 = cumint(S['h']*S['n'][0]*phi, S['k'])
        _, m2 = cumint(S['h']*S['n'][1]*phi, S['k'])
        defect = (abs(m1) + abs(m2))/np.linalg.norm(phi)*np.sqrt(N)
        if defect > 1e-8:
            print("   mode nu = %.10f (absolute units; omega0 = 1): closure defect %.1e -> skipped" % (nu, defect))
            continue
        best = None
        for start in range(40):
            p0 = np.array([rng.uniform(-1.5, 1.5), rng.uniform(0, 2*np.pi), rng.normal(), rng.normal(), rng.normal(),
                           rng.choice([-1, 1])*np.exp(rng.normal())])
            try:
                r = least_squares(resvec, p0, args=(phi, S, A_, B_), method='trf', xtol=1e-14, ftol=1e-14, gtol=1e-14,
                                  max_nfev=3000)
            except Exception as e:
                continue
            val = np.linalg.norm(r.fun)
            if best is None or val < best[0]:
                best = (val, r.x.copy())
        val, x = best
        av, b0, bv, Om, q = unpack(x, A_, B_)
        # resolution check: same base data, mode recomputed at other N (nearest frequency)
        conv = []
        for N2 in (128, 224):
            S2 = setup(A_, B_, N2)
            j = int(np.argmin(np.abs(S2['w'] - 1j*nu)))
            conv.append((N2, abs(S2['w'][j] - 1j*nu), np.linalg.norm(resvec(x, S2['V'][:, j], S2, A_, B_))))
        Y, h, u0, h_t = S['Y'], S['h'], S['u0'], S['h_t']
        h_s = (h_t*(b0 + bv @ Y) - Om*h*u0)/(1.0 + av @ Y)
        print("   mode nu = %.6f: best residual %.3e at rho = %.3f (max|a.Y| = %.6f), Om = %.4g, b0 = %.4g, |b| = %.4g,"
              " max|h_s|/max|h_tau| = %.3g" % (nu, val, x[0], q, Om, b0, np.linalg.norm(bv),
                                                np.max(np.abs(h_s))/np.max(np.abs(h_t))))
        print("      same base data at other N: " + "; ".join("N=%d (|dnu| %.1e) residual %.3e" % c for c in conv))
