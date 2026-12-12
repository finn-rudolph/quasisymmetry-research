"""X142 brief, first test: closed interior nodal curves of W_n on the one-circle kernel.

Linear problem (R21 S5 strategy, Sec. "The linear problem with one and two surfaces"): the first variation of the
azimuthal vacuum field grad(phi) is grad(h), h = h_n(R,z) cos(n phi), with
    L_n h = h_RR + h_R/R + h_zz - n^2 h/R^2 = 0   in the meridional disk D (outer flux torus),
    W_n   = R h_R + n^2 h = 0                     on the outer curve dD
for QS (first order, nonzero toroidal mode n) on the outer torus. A second (inner) QS torus with meridional curve G
needs W_n = 0 on G as well. The one-curve kernel K_n(D) is two-dimensional (Plunk-Helander 2018, Sec. 3.2.2, after
Vekua). So an inner curve exists iff, for some real combination theta, W_n[cos(theta) h1 + sin(theta) h2] has a
closed nodal curve strictly inside D.

Here D is a Euclidean circle (aspect ratio A = R_c/a). Coordinates: hyperbolic polar (q, alpha) about the
hyperbolic centre of D (S5 Sec. "All frequencies for two confocal circular sections"), d = 1:
    R = 1/(cosh q - sinh q cos alpha), z = R sinh q sin alpha, D = {q < q2}, tanh q2 = 1/A.
With f = sqrt(R) h, R^2 (f_RR + f_zz) = (n^2 - 1/4) f, and the regular separated solutions are
    f = y_m(q) cos(m alpha), y_m(q) sin(m alpha),  y_m = tanh(q/2)^m 2F1(-nu, nu+1; m+1; -sinh(q/2)^2), nu = n - 1/2.
W_n/sqrt(R) = f_R + (n^2 - 1/2) f / R.

For each (A, n): the collocation matrix of W_n/sqrt(R) on dD, its smallest singular values (kernel dimension), the
kernel, a check of the kernel at 1.5 M modes, the one-sign test of S5 on the boundary data, and a scan of
theta in [0, pi) for closed zero curves of Q = W_n/(sqrt(R) (q2 - q)) inside D (contourpy on a grid in the
coordinates (q/q2) (cos alpha, sin alpha), mask at q/q2 > RMAX), restricted to the part of the disk where |(Q1, Q2)|
exceeds 1e4 times the float64 round-off scale of the Fourier sums (the "resolved area"; the rest, on the outboard
side, is checked in multiprecision by outboard_hp.py). Also counts grid-local extrema of the phase
Theta = arg(Q1 + i Q2) mod pi (secondary only: the 8-neighbour test is fooled where one of Q1, Q2 dominates and the
phase turns within a cell) and cells with a common zero of (Q1, Q2) by the winding of the phase.

Exit status 3 if a check fails (kernel not resolved). Usage: kernel_scan.py [--quick]
"""
import sys
import time
import numpy as np
from scipy.special import hyp2f1
import contourpy
import mpmath as mp

RMAX = 0.995


def radial(n, m, q, q2=None):
    """y_m(q) and y_m'(q), vectorized in q; m an integer >= 0. With q2: divided by y_m(q2) (no underflow)."""
    nu = n - 0.5
    a, b, c = -nu, nu + 1.0, m + 1.0
    t = np.tanh(q / 2)
    w = -np.sinh(q / 2) ** 2
    F = hyp2f1(a, b, c, w)
    Fp = a * b / c * hyp2f1(a + 1, b + 1, c + 1, w)
    t2 = 1.0 if q2 is None else np.tanh(q2 / 2)
    F2 = 1.0 if q2 is None else hyp2f1(a, b, c, -np.sinh(q2 / 2) ** 2)
    tm = (t / t2) ** m
    dtm = 0.0 if m == 0 else m * (t / t2) ** (m - 1) * (0.5 / np.cosh(q / 2) ** 2) / t2
    y = tm * F / F2
    yp = (dtm * F + tm * Fp * (-np.sinh(q) / 2)) / F2
    return y, yp


def radial_mp(n, m, q):
    nu = mp.mpf(n) - mp.mpf(1) / 2
    q = mp.mpf(q)
    return mp.tanh(q / 2) ** m * mp.hyp2f1(-nu, nu + 1, m + 1, -mp.sinh(q / 2) ** 2)


def geometry(q, al):
    """R, z and (q_R, alpha_R) at hyperbolic polar points."""
    ch, sh, ca, sa = np.cosh(q), np.sinh(q), np.cos(al), np.sin(al)
    Dn = ch - sh * ca
    R = 1.0 / Dn
    z = sh * sa / Dn
    R_q = -(sh - ch * ca) / Dn ** 2
    R_a = -(sh * sa) / Dn ** 2
    z_q = ch * sa / Dn - sh * sa * (sh - ch * ca) / Dn ** 2
    z_a = sh * ca / Dn - sh * sa * (sh * sa) / Dn ** 2
    det = R_q * z_a - R_a * z_q
    q_R = z_a / det
    a_R = -z_q / det
    return R, z, q_R, a_R


def columns(n, M, q, al, q2, parity=None):
    """Values of f and of W/sqrt(R) for the basis cos(m al) (m=0..M), sin(m al) (m=1..M), radial parts
    normalized to 1 at q2. parity='even' keeps the cosines, 'odd' the sines. Returns (f, Wr)."""
    R, z, q_R, a_R = geometry(q, al)
    kinds = [(m, kd) for m in range(M + 1) for kd in ((0, 1) if m > 0 else (0,))
             if parity is None or (parity == "even") == (kd == 0)]
    f = np.empty((q.size, len(kinds)))
    Wr = np.empty((q.size, len(kinds)))
    cache = {}
    for k, (m, kind) in enumerate(kinds):
        if m not in cache:
            cache = {m: radial(n, m, q, q2)}
        y, yp = cache[m]
        if kind == 0:
            ang, dang = np.cos(m * al), -m * np.sin(m * al)
        else:
            ang, dang = np.sin(m * al), m * np.cos(m * al)
        fv = y * ang
        f[:, k] = fv
        Wr[:, k] = q_R * yp * ang + a_R * y * dang + (n * n - 0.5) * fv / R
    return f, Wr


def kernel(n, M, q2, parity=None):
    """Smallest singular values (relative) and kernel vector(s) of W/sqrt(R) on the boundary circle."""
    Na = 4 * M + 16
    al = 2 * np.pi * (np.arange(Na) + 0.5) / Na
    q = np.full(Na, q2)
    _, A = columns(n, M, q, al, q2, parity)
    scale = np.linalg.norm(A, axis=0)
    U, s, Vt = np.linalg.svd(A / scale, full_matrices=False)
    k = 2 if parity is None else 1
    ker = (Vt[-k:].T / scale[:, None])
    return s / s[0], ker


class Field:
    """Evaluates f and W/sqrt(R) of the even and odd kernel vectors at arbitrary points, radial functions by
    cubic splines on a fine q grid."""

    def __init__(self, n, M, q2, ce, co, Nq=3000):
        from scipy.interpolate import CubicSpline
        self.n, self.M, self.q2, self.ce, self.co = n, M, q2, ce[:, 0], co[:, 0]
        qg = q2 * (1 - np.cos(np.linspace(0, np.pi / 2, Nq)))  # clustered near q2
        qg = np.unique(np.concatenate([qg, np.linspace(0, q2, Nq)]))
        self.sp = []
        for m in range(M + 1):
            y, yp = radial(n, m, qg, q2)
            self.sp.append((CubicSpline(qg, y), CubicSpline(qg, yp)))

    def __call__(self, q, al):
        R, z, q_R, a_R = geometry(q, al)
        out = {}
        for name, c, trig, dtrig in (("e", self.ce, np.cos, lambda x: -np.sin(x)),
                                     ("o", self.co, np.sin, np.cos)):
            f = np.zeros_like(q)
            fR = np.zeros_like(q)
            nz = np.zeros_like(q)  # sum of |terms| of W/sqrt(R): round-off scale
            for m in range(self.M + 1):
                if name == "e":
                    cm = c[m]
                else:
                    if m == 0:
                        continue
                    cm = c[m - 1]
                ys, yps = self.sp[m]
                y, yp = ys(q), yps(q)
                ang, dang = trig(m * al), m * dtrig(m * al)
                f += cm * y * ang
                fR += cm * (q_R * yp * ang + a_R * y * dang)
                nz += abs(cm) * (np.abs(q_R * yp) + np.abs(a_R) * m * np.abs(y) + self.n ** 2 * np.abs(y) / R)
            out[name] = (f, fR + (self.n ** 2 - 0.5) * f / R, 1e-16 * nz)
        return R, z, out


def choose_M(n, A):
    c = 1.6 if A < 1.4 else (1.0 if A < 3 else 0.6)
    return int(min(420, max(64, c * n * n + 48)))


def scan(n, A, M, Ng=400, Ntheta=360):
    q2 = np.arctanh(1.0 / A)
    M2 = int(1.5 * M)
    res = {}
    for par in ("even", "odd"):
        s, K = kernel(n, M, q2, par)
        s2, K2 = kernel(n, M2, q2, par)
        res[par] = (s, K, s2, K2)
    gap = min(res["even"][2][-2], res["odd"][2][-2])
    kres = max(res["even"][2][-1], res["odd"][2][-1])
    F1 = Field(n, M, q2, res["even"][1], res["odd"][1])
    F2 = Field(n, M2, q2, res["even"][3], res["odd"][3])
    # boundary data of h = f/sqrt(R) (one-sign test) and kernel convergence M vs 1.5 M on the boundary
    Na = 1440
    alb = 2 * np.pi * (np.arange(Na) + 0.5) / Na
    qb = np.full(Na, q2 * (1 - 1e-12))
    Rb, _, o2 = F2(qb, alb)
    _, _, o1 = F1(qb, alb)
    dist = 0.0
    for nm in ("e", "o"):
        a, b = o1[nm][0], o2[nm][0]
        a, b = a / np.linalg.norm(a), b / np.linalg.norm(b)
        dist = max(dist, min(np.linalg.norm(a - b), np.linalg.norm(a + b)))
    he, ho = o2["e"][0] / np.sqrt(Rb), o2["o"][0] / np.sqrt(Rb)
    th = np.pi * np.arange(Ntheta) / Ntheta
    comb = np.cos(th)[None, :] * he[:, None] + np.sin(th)[None, :] * ho[:, None]
    onesign = float(np.mean((comb.min(axis=0) > 0) | (comb.max(axis=0) < 0)))
    even_onesign = bool(he.min() > 0 or he.max() < 0)
    upper = np.sin(alb) > 0
    odd_onesign_upper = bool(ho[upper].min() > 0 or ho[upper].max() < 0)
    # interior grid in the coordinates (q/q2)(cos al, sin al)
    x = np.linspace(-1, 1, Ng)
    dx = x[1] - x[0]
    X, Y = np.meshgrid(x, x, indexing="xy")
    rho = np.hypot(X, Y)
    inside = rho <= RMAX
    q = q2 * rho[inside]
    al = np.arctan2(Y[inside], X[inside])
    _, _, o = F2(q, al)
    Q1 = np.full(X.shape, np.nan)
    Q2 = np.full(X.shape, np.nan)
    Q1[inside] = o["e"][1] / (q2 - q)
    Q2[inside] = o["o"][1] / (q2 - q)
    # resolved where |(Q1, Q2)| exceeds 1e4 times the round-off scale of the sums
    noise = np.full(X.shape, np.nan)
    noise[inside] = np.hypot(o["e"][2], o["o"][2]) / (q2 - q)
    resolved = np.hypot(Q1, Q2) > 1e4 * noise
    frac_res = float(np.sum(resolved) / np.sum(inside))
    Q1[~resolved] = np.nan
    Q2[~resolved] = np.nan
    nrm = np.nanmax(np.hypot(Q1, Q2))
    Q1 /= nrm
    Q2 /= nrm
    closed = []
    for t in th:
        Z = np.cos(t) * Q1 + np.sin(t) * Q2
        gen = contourpy.contour_generator(X, Y, Z, line_type=contourpy.LineType.SeparateCode)
        pts, codes = gen.lines(0.0)
        for p, c in zip(pts, codes):
            r = np.hypot(p[:, 0], p[:, 1])
            if c[-1] == 79 and r.max() < RMAX - 2.5 * dx:
                closed.append((float(t), len(p), float(r.max())))
    # local extrema of Theta = arg(Q1 + i Q2) mod pi (8-neighbour test, vectorized)
    Th = np.arctan2(Q2, Q1)
    core = (resolved & (rho < RMAX - 3 * dx))[1:-1, 1:-1]
    signs = []
    for di in (-1, 0, 1):
        for dj in (-1, 0, 1):
            if di == 0 and dj == 0:
                continue
            nb = Th[1 + di:Ng - 1 + di, 1 + dj:Ng - 1 + dj]
            signs.append(np.angle(np.exp(2j * (nb - Th[1:-1, 1:-1]))) / 2)
    signs = np.array(signs)
    ext = int(np.sum(core & (np.all(signs > 0, axis=0) | np.all(signs < 0, axis=0))))
    # common zeros of Q1, Q2: cells with winding of arg(Q1 + i Q2) equal to +-2 pi
    a00, a01, a11, a10 = Th[:-1, :-1], Th[:-1, 1:], Th[1:, 1:], Th[1:, :-1]
    tot = sum(np.angle(np.exp(1j * (b - a))) for a, b in ((a00, a01), (a01, a11), (a11, a10), (a10, a00)))
    tot = np.nan_to_num(tot)
    wind_pos = int(np.sum(tot > np.pi))
    wind_neg = int(np.sum(tot < -np.pi))
    return dict(A=A, n=n, M=M, q2=q2, gap=gap, kres=kres, dist=dist, onesign=onesign, even_onesign=even_onesign,
                odd_onesign_upper=odd_onesign_upper, closed=closed, extrema=ext, zeros=(wind_pos, wind_neg), frac_res=frac_res,
                grids=(X, Y, Q1, Q2))


def checks():
    """Basis check against mpmath, harmonicity of a kernel element by finite differences, n = 1 sanity case,
    positive control of the closed-curve detector."""
    ok = True
    x = np.linspace(-1, 1, 400)
    X, Y = np.meshgrid(x, x, indexing="xy")
    Z = (X - 0.5) ** 2 + (Y - 0.2) ** 2 - 0.01
    Z[np.hypot(X, Y) > RMAX] = np.nan
    pts, codes = contourpy.contour_generator(X, Y, Z, line_type=contourpy.LineType.SeparateCode).lines(0.0)
    found = any(c[-1] == 79 for c in codes)
    Z2 = X - 0.3
    Z2[np.hypot(X, Y) > RMAX] = np.nan
    pts, codes = contourpy.contour_generator(X, Y, Z2, line_type=contourpy.LineType.SeparateCode).lines(0.0)
    none = not any(c[-1] == 79 for c in codes)
    print(f"control of the closed-curve detector: blob found {found}, none for a linear field {none}")
    ok &= found and none
    for n, m, q in ((2, 0, 0.7), (7, 5, 1.1), (16, 30, 0.5), (24, 3, 1.2)):
        y, _ = radial(n, m, np.array([q]))
        ym = float(radial_mp(n, m, q))
        rel = abs(y[0] - ym) / abs(ym)
        print(f"check basis n={n} m={m} q={q}: rel err {rel:.1e}")
        ok &= rel < 1e-10
    # harmonicity of h = f/sqrt(R) of the first kernel vector, n=3, A=2, via finite differences in (R,z)
    n, A, M = 3, 2.0, 40
    q2 = np.arctanh(1 / A)
    s, K = kernel(n, M, q2)

    def h_at(Rv, zv):
        # inverse map: cosh q = (R^2+z^2+1)/(2R); alpha from the circle position
        chq = (Rv ** 2 + zv ** 2 + 1) / (2 * Rv)
        q = np.arccosh(chq)
        ca = (chq - 1 / Rv) / np.sinh(q)
        sa = zv / (Rv * np.sinh(q))
        al = np.arctan2(sa, ca)
        f, _ = columns(n, M, np.atleast_1d(q), np.atleast_1d(al), q2)
        return (f @ K[:, :1])[:, 0] / np.sqrt(Rv)

    R0, z0 = 1.05, 0.12
    rr = []
    for e in (2e-3, 1e-3):
        hc = h_at(np.array(R0), np.array(z0))
        hRR = (h_at(np.array(R0 + e), np.array(z0)) - 2 * hc + h_at(np.array(R0 - e), np.array(z0))) / e ** 2
        hzz = (h_at(np.array(R0), np.array(z0 + e)) - 2 * hc + h_at(np.array(R0), np.array(z0 - e))) / e ** 2
        hR = (h_at(np.array(R0 + e), np.array(z0)) - h_at(np.array(R0 - e), np.array(z0))) / (2 * e)
        res = (hRR + hR / R0 + hzz - n * n * hc / R0 ** 2)[0]
        scale_ = abs(n * n * hc[0] / R0 ** 2) + abs(hRR[0]) + abs(hzz[0])
        rr.append(abs(res) / scale_)
    print(f"check L_n h = 0 at an interior point (n=3, A=2): residual/scale {rr[0]:.1e} (step 2e-3), "
          f"{rr[1]:.1e} (step 1e-3); ratio {rr[0] / rr[1]:.2f} (4 = pure O(step^2) truncation)")
    ok &= rr[1] < 1e-4 and 3.0 < rr[0] / rr[1] < 5.0
    # n = 1: h = (a + b z)/R has W_1 = 0 identically; the kernel should be exactly that span
    n, A, M = 1, 2.0, 30
    q2 = np.arctanh(1 / A)
    s, K = kernel(n, M, q2)
    al = np.linspace(0, 2 * np.pi, 50, endpoint=False)
    q = np.full(50, 0.6 * q2)
    f, Wr = columns(n, M, q, al, q2)
    f, Wr = f @ K, Wr @ K
    R, z, _, _ = geometry(q, al)
    h = f / np.sqrt(R)[:, None]
    basis = np.stack([1 / R, z / R], axis=1)
    resid = np.linalg.lstsq(basis, h, rcond=None)[1]
    rel = float(np.sqrt(resid.max()) / np.linalg.norm(h))
    print(f"check n=1 kernel is span(1/R, z/R): rel residual {rel:.1e}; interior |W| {np.abs(Wr).max():.1e}; "
          f"sv tail {s[-3]:.1e} {s[-2]:.1e} {s[-1]:.1e}")
    ok &= rel < 1e-8
    return ok


def main():
    quick = "--quick" in sys.argv
    t0 = time.time()
    if not checks():
        print("INCOMPLETE: a basic check failed")
        sys.exit(3)
    if quick:
        cases = [(2.0, n) for n in (2, 5, 10)]
    else:
        cases = [(A, n) for A in (10.0, 3.0, 1.5) for n in (2, 3, 4, 6, 8, 12, 16)]
        cases += [(2.0, n) for n in (2, 4, 8, 12, 16)]
        cases += [(1.2, n) for n in (2, 3, 4, 6, 8)]
    bad = []
    print("A n M | sv2/sv1 (gap) sv1 (kernel), even and odd, at 1.5M | kernel change M->1.5M | "
          "one-sign fraction of theta; even one-sign; odd one-sign on z>0 | #closed nodal curves (theta range) | "
          "#Theta extrema | #common zeros (+,-) | resolved area fraction")
    for A, n in cases:
        M = choose_M(n, A)
        r = scan(n, A, M)
        th_closed = sorted({round(c[0], 4) for c in r["closed"]})
        span = f"[{th_closed[0]:.3f}..{th_closed[-1]:.3f}] n_theta={len(th_closed)}" if th_closed else "-"
        print(f"{A:5.2f} {n:2d} {M:3d} | {r['gap']:.1e} {r['kres']:.1e} | {r['dist']:.1e} | {r['onesign']:.3f} "
              f"{r['even_onesign']} {r['odd_onesign_upper']} | {len(r['closed'])} {span} | {r['extrema']} | "
              f"{r['zeros']} | {r['frac_res']:.3f}", flush=True)
        if not (r["kres"] < 1e-9 and r["gap"] > 1e-3 and r["dist"] < 1e-4):
            bad.append((A, n))
    print(f"time {time.time() - t0:.0f} s")
    if bad:
        print(f"UNRESOLVED kernel for (A, n) in {bad}: those rows are not results")
        sys.exit(3)


if __name__ == "__main__":
    main()
