"""X141 brief, first test: conditioning of the linearized one-surface QS map at a round torus, for high toroidal modes.

Reference: B0 = grad(phi), the solid torus whose meridional section is the disk of radius a about (R, z) = (1, 0).
First variation in the reflection class: B = grad(phi + eps h), h = h_n(R, z) sin(n phi), with
  L_n h_n = h_RR + h_R / R + h_zz - n^2 h_n / R^2 = 0 in the disk,
  Neumann data g = d_nu h_n on the circle (= -n rho_n / R^2 for the boundary displacement rho_n cos(n phi)),
  trace of delta(B.grad|B|^2) on the circle: proportional to W_n = R d_R h_n + n^2 h_n
(S5, rounds/R21/strategy/strategy.tex, eq. (oblique); Plunk-Helander 2018 eqs. (31), (34) with P1 = R h).
The map T_n: g -> W_n|circle is the linearized one-surface condition. We compute its singular values (L^2 of
arclength on both sides) on each z-parity, with the exact interior basis of toroidal harmonics
  u_m = sqrt(cosh tau - cos sigma) Q^n_{m-1/2}(cosh tau) {cos, sin}(m sigma),  tau > tau0 inside,
normalized at tau0, so only the logarithmic derivatives of Q at tau0 are needed (continued fraction in the degree).

Question: is the smallest nonzero singular value polynomially small in n (tame right inverse) or exponentially small
(infinitely many near-solvability conditions at the inboard equator)? Restricting to a finite basis can only raise
the k-th smallest singular value (Courant-Fischer), so M is doubled to check convergence.

Usage: python oblique_svd.py [--validate] [a n M] ...
"""
import sys
import numpy as np
import mpmath as mp


def logderiv_Q(n, x, M, extra=400):
    """lam[m] = d/dtau log Q^n_{m-1/2}(cosh tau) at x = cosh tau, m = 0..M (minimal solution in the degree)."""
    mu = float(n)
    nmax = M + extra
    # r[k] = Q_{nu}/Q_{nu-1} with nu = k + 1/2, k = 0..nmax
    r = np.zeros(nmax + 2)
    rr = x - np.sqrt(x * x - 1.0)
    for k in range(nmax + 1, -1, -1):
        nu = k + 0.5
        rr = (nu + mu) / ((2 * nu + 1) * x - (nu - mu + 1) * rr)
        r[k] = rr
    lam = np.empty(M + 1)
    s = np.sqrt(x * x - 1.0)
    for m in range(M + 1):
        nu = m - 0.5
        # (x^2-1) Q'_nu = (nu - mu + 1) Q_{nu+1} - (nu + 1) x Q_nu ; Q_{nu+1}/Q_nu = r[m] (nu+1 = m + 1/2)
        dlog_dx = ((nu - mu + 1) * r[m] - (nu + 1) * x) / (x * x - 1.0)
        lam[m] = s * dlog_dx
    return lam


def validate():
    mp.mp.dps = 40
    worst = 0.0
    for (n, a) in [(1, 0.3), (2, 0.1), (2, 0.3), (8, 0.2), (32, 0.1), (32, 0.3)]:
        x = 1.0 / a
        lam = logderiv_Q(n, x, 400)
        for m in [0, 1, 2, 5, 17, 60, 200, 400]:
            X = mp.mpf(1) / mp.mpf(a)
            f = lambda t: mp.legenq(m - mp.mpf(1) / 2, n, mp.cosh(t), type=3)  # (degree, order, z)
            t0 = mp.acosh(X)
            q = f(t0)
            dq = mp.diff(f, t0)
            ref = dq / q
            if not mp.isfinite(ref):
                continue
            err = abs(lam[m] - float(ref.real)) / max(1.0, abs(float(ref.real)))
            worst = max(worst, err)
            print(f"validate n={n} a={a} m={m}: cf {lam[m]:.12e} mpmath {float(ref.real):.12e} relerr {err:.1e}")
    print(f"validate: worst relative error {worst:.1e}")
    return worst


def operator(a, n, M, parity, Nsig=None):
    """Return (Wc, Gc, sigma, R, z, wts): boundary values of W and g for basis m = 0..M (parity 'even' or 'odd')."""
    x = 1.0 / a
    tau0 = np.arccosh(x)
    d = np.sqrt(1.0 - a * a)
    sh = np.sinh(tau0)
    if Nsig is None:
        Nsig = 3 * M + 64
    sig = 2 * np.pi * (np.arange(Nsig) + 0.5) / Nsig
    c = x - np.cos(sig)
    S = np.sqrt(c)
    dS_t = sh / (2 * S)
    dS_s = np.sin(sig) / (2 * S)
    R = d * sh / c
    z = d * np.sin(sig) / c
    s = d / c
    dR_t = d * (1 - x * np.cos(sig)) / c**2
    dR_s = -d * sh * np.sin(sig) / c**2
    lam = logderiv_Q(n, x, M)
    ms = np.arange(M + 1)
    if parity == 'even':
        ms_use = ms
        cs = np.cos(np.outer(sig, ms_use))
        dcs = -np.sin(np.outer(sig, ms_use)) * ms_use
    else:
        ms_use = ms[1:]
        cs = np.sin(np.outer(sig, ms_use))
        dcs = np.cos(np.outer(sig, ms_use)) * ms_use
    lam_use = lam[ms_use]
    u = S[:, None] * cs
    u_t = (dS_t[:, None] + S[:, None] * lam_use[None, :]) * cs
    u_s = dS_s[:, None] * cs + S[:, None] * dcs
    hR = (u_t * dR_t[:, None] + u_s * dR_s[:, None]) / (s**2)[:, None]
    Wc = R[:, None] * hR + n * n * u
    Gc = -u_t / s[:, None]          # outward normal derivative (interior is tau > tau0)
    wts = s * (2 * np.pi / Nsig)     # arclength weights
    return Wc, Gc, sig, R, z, wts, ms_use


def svd_T(a, n, M, parity):
    Wc, Gc, sig, R, z, wts, ms_use = operator(a, n, M, parity)
    sw = np.sqrt(wts)[:, None]
    Wq = sw * Wc
    Gq = sw * Gc
    Q, Rg = np.linalg.qr(Gq)
    T = np.linalg.solve(Rg.T, Wq.T).T     # Wq Rg^{-1}
    U, sv, Vt = np.linalg.svd(T, full_matrices=False)
    order = np.argsort(sv)
    sv = sv[order]
    Vt = Vt[order]
    # right singular vectors in coefficient space: c = Rg^{-1} v ; Neumann data g = Gc c
    out = []
    for k in range(4):
        cvec = np.linalg.solve(Rg, Vt[k])
        g = Gc @ cvec
        j = np.argmax(np.abs(g))
        # dominant Fourier index of g in sigma
        gh = np.abs(np.fft.rfft(g))
        kdom = int(np.argmax(gh[1:]) + 1) if len(gh) > 1 else 0
        # fraction of g's L2 mass (arclength) within |sigma - pi| < 0.5
        mass = np.sum(wts * g**2)
        near_in = np.sum((wts * g**2)[np.abs(sig - np.pi) < 0.5]) / mass
        out.append((sv[k], sig[j], kdom, near_in))
        if k == 0 and n == 1:
            # n = 1: the kernel must be the rigid motions h = 1/R (even) and z/R (odd)
            x = 1.0 / a
            cs = np.cos(np.outer(sig, ms_use)) if parity == 'even' else np.sin(np.outer(sig, ms_use))
            hb = (np.sqrt(x - np.cos(sig))[:, None] * cs) @ cvec
            ref = 1.0 / R if parity == 'even' else z / R
            coef = np.sum(wts * hb * ref) / np.sum(wts * ref * ref)
            res = np.sqrt(np.sum(wts * (hb - coef * ref)**2) / np.sum(wts * hb**2))
            print(f"        n=1 check ({parity}): kernel trace vs {'1/R' if parity == 'even' else 'z/R'}: "
                  f"relative L2 residual {res:.1e}")
    return sv, out


def x_minus_cos(a, sig):
    return 1.0 / a - np.cos(sig)


def predicted_ksigma(a, n):
    """Poloidal sigma-frequency of the inboard characteristic point: xi = sqrt(n^4 - n^2)/R_in, k = xi * s(pi)."""
    x = 1.0 / a
    d = np.sqrt(1 - a * a)
    Rin = 1 - a
    s_pi = d / (x + 1)
    return np.sqrt(n**4 - n**2) / Rin * s_pi


def run(a, n, M):
    print(f"\n=== a={a} n={n} M={M}  a*n^2={a*n*n:.1f}  predicted inboard sigma-frequency ~{predicted_ksigma(a, n):.0f}")
    for parity in ['even', 'odd']:
        sv, out = svd_T(a, n, M, parity)
        line = "  ".join(f"s{k+1}={o[0]:.3e}(at sigma={o[1]:.2f}, k~{o[2]}, inboard mass {o[3]:.2f})"
                         for k, o in enumerate(out))
        print(f"  {parity:4s}: {line}")
        print(f"        largest sv {sv[-1]:.3e}; count(sv<1e-8) = {int(np.sum(sv < 1e-8))}; "
              f"s2*sqrt(a n^2) = {sv[1]*np.sqrt(a*n*n):.3f}")
    sys.stdout.flush()


if __name__ == '__main__':
    args = sys.argv[1:]
    if args and args[0] == '--validate':
        w = validate()
        if w > 1e-8:
            print("validation FAILED")
            sys.exit(1)
        args = args[1:]
    if not args:
        sys.exit(0)
    vals = list(map(float, args))
    for i in range(0, len(vals), 3):
        a, n, M = vals[i], int(vals[i + 1]), int(vals[i + 2])
        run(a, n, M)
