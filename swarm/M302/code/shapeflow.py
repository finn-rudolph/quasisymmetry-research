"""M302 NOTES section 4 (exploratory, numerical): spectrum of the linearized planar shape flow about a rigid profile.

Planar lines with a common speed profile h(tau) evolve (gauge: xi^sig has no in-plane part, beta_sig = I) by
    th_sig = I Phi(th),  Phi(th) = th_tau + (1/h) d_tau(h_tau / th_tau).
Rigid (congruent) profiles: the curve turns about p with omega0 = 1, h = support function about p at the point,
i.e. dS/dtau = H(S) with H = <T, e3 x (Y - p)>; then Phi = 1. Linearization in the turning angle:
    L delta = delta_tau - (1/h) d_tau((h_tau / u0^2) delta_tau),  u0 = th_tau.
Purely imaginary eigenvalues i*lam of L are linear sigma-periodic shape oscillations (period 2 pi/(I lam)).
Numerics only (float64, Fourier collocation); this is a probe for the hand-off, not a result.
"""
import numpy as np


def fourier_diff(N, T):
    k = np.fft.fftfreq(N, d=1.0/N)*2*np.pi/T
    k[N//2] = 0.0
    F = np.fft.fft(np.eye(N), axis=0)
    D = np.real(np.fft.ifft(1j*k[:, None]*F, axis=0))
    return D


def rigid_profile(a, b, N):
    # ellipse x = a cos t, y = b sin t about p = 0, counterclockwise; tau from dS/dtau = H
    M = 20000
    t = np.linspace(0, 2*np.pi, M, endpoint=False)
    x, y = a*np.cos(t), b*np.sin(t)
    xt, yt = -a*np.sin(t), b*np.cos(t)
    sp_ = np.hypot(xt, yt)
    Tx, Ty = xt/sp_, yt/sp_
    H = Tx*(-y) * (-1) * 0 + (x*Ty - y*Tx)   # <T, e3 x Y> = x T_y - y T_x
    dtau_dt = sp_/H                           # dtau = dS/H
    tau_t = np.concatenate([[0], np.cumsum(0.5*(dtau_dt[1:] + dtau_dt[:-1]))*(t[1] - t[0])])
    T0 = tau_t[-1] + 0.5*(dtau_dt[-1] + dtau_dt[0])*(t[1] - t[0])
    tau_grid = np.linspace(0, T0, N, endpoint=False)
    t_of_tau = np.interp(tau_grid, tau_t, t)
    # evaluate on the tau grid
    tt = t_of_tau
    x, y = a*np.cos(tt), b*np.sin(tt)
    xt, yt = -a*np.sin(tt), b*np.cos(tt)
    sp_ = np.hypot(xt, yt)
    Tx, Ty = xt/sp_, yt/sp_
    h = x*Ty - y*Tx
    kappa = a*b/sp_**3
    u0 = h*kappa
    return tau_grid, T0, h, u0


def run(a, b, N=192):
    tau, T0, h, u0 = rigid_profile(a, b, N)
    D = fourier_diff(N, T0)
    h_t = D @ h
    # check rigidity Phi = 1
    Phi = u0 + (D @ (h_t/u0))/h
    c = h_t/u0**2
    L = D - np.diag(1/h) @ D @ np.diag(c) @ D
    ev = np.linalg.eigvals(L)
    return T0, np.max(np.abs(Phi - 1)), ev


for (a, b) in [(1.0, 0.8), (1.0, 0.6)]:
    T0, err, ev = run(a, b)
    lam = 2*np.pi/T0
    # keep low modes (|ev| small compared with the grid scale)
    sel = ev[np.abs(ev) < 12*lam]
    sel = sel[np.argsort(np.abs(sel))]
    print("ellipse a=%.2f b=%.2f: T0=%.6f, max|Phi-1| = %.2e" % (a, b, T0, err))
    for e in sel[:14]:
        print("   eig/(2pi/T0) = %+.6f %+.6fi" % (e.real/lam, e.imag/lam))
    nim = np.sum((np.abs(sel.real) < 1e-6*lam) & (np.abs(sel.imag) > 1e-3*lam))
    print("   low eigenvalues with |Re| < 1e-6 and Im != 0: %d of %d" % (nim, len(sel)))


# ---- is the first nontrivial eigenvector an affine-plus-sliding mode? ----
def affine_modes(a, b, N=192):
    """delta th for Y -> (1 + eps A) Y(tau + eps r), (h r)_tau = -h <T, A T> (+ c/h sliding), on the tau grid"""
    M = 20000
    t = np.linspace(0, 2*np.pi, M, endpoint=False)
    tau, T0, h, u0 = rigid_profile(a, b, N)
    # recompute geometry on the tau grid
    x_, y_, _, _ = None, None, None, None
    D = fourier_diff(N, T0)
    # rebuild t(tau) as in rigid_profile
    xs, ys = a*np.cos(t), b*np.sin(t)
    xt, yt = -a*np.sin(t), b*np.cos(t)
    sp_ = np.hypot(xt, yt)
    Tx, Ty = xt/sp_, yt/sp_
    H = xs*Ty - ys*Tx
    dtau_dt = sp_/H
    tau_t = np.concatenate([[0], np.cumsum(0.5*(dtau_dt[1:] + dtau_dt[:-1]))*(t[1] - t[0])])
    tt = np.interp(tau, tau_t, t)
    xt, yt = -a*np.sin(tt), b*np.cos(tt)
    sp_ = np.hypot(xt, yt)
    T = np.stack([xt/sp_, yt/sp_])
    n = np.stack([-T[1], T[0]])
    k = np.fft.fftfreq(N, d=1.0/N)*2*np.pi/T0
    modes = []
    for A in [np.array([[1., 0], [0, -1]]), np.array([[0., 1], [1, 0]]), np.array([[1., 0], [0, 1]])]:
        AT = A @ T
        g = -h*np.sum(T*AT, axis=0)
        g = g - g.mean()            # mean part is compensated by the scale mode below
        G = np.fft.fft(g)
        Ghat = np.where(k != 0, G/(1j*np.where(k != 0, k, 1)), 0)
        hr = np.real(np.fft.ifft(Ghat))
        r = hr/h
        modes.append(np.sum(n*AT, axis=0) + u0*r)
    modes.append(u0*(1/h))          # sliding
    modes.append(np.ones(N))        # rotation
    return np.array(modes).T, D, h, u0


for (a, b) in [(1.0, 0.8), (1.0, 0.6)]:
    T0, err, ev = run(a, b)
    tau, T0, h, u0 = rigid_profile(a, b, 192)
    D = fourier_diff(192, T0)
    c = (D @ h)/u0**2
    L = D - np.diag(1/h) @ D @ np.diag(c) @ D
    w, V = np.linalg.eig(L)
    lam = 2*np.pi/T0
    target = (a*a + b*b)/(2*a*b)
    i = np.argmin(np.abs(w - 1j*target*lam))
    v = V[:, i]
    B, _, _, _ = affine_modes(a, b)
    coef, res, rk, sv = np.linalg.lstsq(B.astype(complex), v, rcond=None)
    rel = np.linalg.norm(B @ coef - v)/np.linalg.norm(v)
    print("ellipse %.2f x %.2f: eigenvalue/(2pi/T0) = %.8f i (expected (a^2+b^2)/(2ab) = %.8f); "
          "eigenvector residual off the affine+sliding span: %.2e" % (a, b, (w[i]/lam).imag, target, rel))
    # invariance of the span under L: residual of L B off span(B)
    LB = L @ B
    C2, _, _, _ = np.linalg.lstsq(B, LB, rcond=None)
    print("   L maps the affine+sliding span into itself? relative residual %.2e"
          % (np.linalg.norm(B @ C2 - LB)/np.linalg.norm(LB)))
