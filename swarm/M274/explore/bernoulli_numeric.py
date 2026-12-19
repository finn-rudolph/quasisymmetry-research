"""Exploration (lane M274), NUMERICAL (float64): is there an axisymmetric equilibrium with a regular axis and one
torus of constant strength?  B = grad psi x grad phi + F grad phi with F constant and p' = -alpha constant, so
    psi_RR - psi_R / R + psi_zz = alpha R^2,   in q = R^2, w = z^2:   4 q psi_qq + 2 psi_w + 4 w psi_ww = alpha q.
    psi = (alpha/8) q^2 + sum_n c_n h_n,   h_n = sum_j w^j g_{n,j}(q),  g_{n,0} = T_n((q - qc)/delta) (Chebyshev),
    g_{n,j+1} = -2 q g_{n,j}'' / ((j+1)(2j+1))       (the homogeneous solutions, even in z, of degree n in q).
Wanted on the level psi = 0, a closed curve through (Rin, 0) and (Rout, 0):
    |grad psi|^2 = kappa R^2 - F^2,   i.e. |B|^2 = kappa on that torus.
Unknowns c_0..c_K, kappa, F^2; collocation on the level curve, least squares (Levenberg-Marquardt in float64),
then Gauss-Newton refinement with the residual in numpy longdouble (80-bit, about 1e-19): float64 stalls near 1e-7
because the basis functions with large n are nearly dependent on the curve.
A residual that falls geometrically with K is evidence for an exact analytic solution; it is not a proof.
Usage: bernoulli_numeric.py Rin Rout [Kmax]"""
import sys
import numpy as np
from numpy.polynomial import chebyshev as Ch
from scipy.optimize import least_squares, minimize_scalar

FT = np.longdouble
Rin, Rout = FT(sys.argv[1]), FT(sys.argv[2])
Kmax = int(sys.argv[3]) if len(sys.argv) > 3 else 20
alpha = FT(8)
half = FT(1) / 2
Rc, eps = half * (Rin + Rout), half * (Rout - Rin)
qc, delta = half * (Rin ** 2 + Rout ** 2), half * (Rout ** 2 - Rin ** 2)

def build(K):
    """M[j, n, :] = Chebyshev coefficients (in xi = (q - qc)/delta) of g_{n,j}; D[j] those of d g_{n,j} / dq.
    g_{n,j} has degree n - j in q, so the recurrence ends at j = n - 1 and h_n is an exact polynomial solution of the
    homogeneous equation. The assertion checks that no term was cut off."""
    J = max(K, 1)
    M = np.zeros((J, K + 1, K + 1), dtype=FT)
    D = np.zeros((J, K + 1, K + 1), dtype=FT)
    for n in range(K + 1):
        g = np.zeros(K + 1, dtype=FT)
        g[n] = 1
        ended = False
        for j in range(J):
            M[j, n, :] = g
            d1 = Ch.chebder(g) / delta
            D[j, n, :len(d1)] = d1
            d2 = Ch.chebder(g, 2) / delta ** 2
            if not np.any(d2):
                ended = True
                break
            qd2 = Ch.chebadd(qc * d2, delta * Ch.chebmulx(d2))
            assert not np.any(qd2[K + 1:])
            qd2 = qd2[:K + 1]
            g = np.zeros(K + 1, dtype=FT)
            g[:len(qd2)] = -2 * qd2 / FT((j + 1) * (2 * j + 1))
        assert ended, "the series of h_%d was cut off" % n
    return M, D

def evaluate(c, MD, R, z):
    """psi, psi_R, psi_z"""
    M, D = MD
    R, z, c = np.asarray(R, dtype=FT), np.asarray(z, dtype=FT), np.asarray(c, dtype=FT)
    q, w = R * R, z * z
    xi = (q - qc) / delta
    psi, pq, pw = alpha / 8 * q * q, alpha / 4 * q, np.zeros_like(q)
    for j in range(M.shape[0]):
        G = Ch.chebval(xi, c @ M[j])
        dG = Ch.chebval(xi, c @ D[j])
        psi = psi + w ** j * G
        pq = pq + w ** j * dG
        if j > 0:
            pw = pw + j * w ** (j - 1) * G
    return psi, 2 * R * pq, 2 * z * pw

def curve(c, MD, th, centre=None, level=0.0, start=None):
    """points of the level on the rays from the centre: vectorised Newton"""
    th = np.asarray(th, dtype=FT)
    c0 = Rc if centre is None else centre
    ct, st = np.cos(th), np.sin(th)
    rho = (eps if start is None else start) * np.ones_like(th)
    for _ in range(80):
        psi, pR, pz = evaluate(c, MD, c0 + rho * ct, rho * st)
        d = pR * ct + pz * st
        if np.any(d <= 0) or not np.all(np.isfinite(psi)):
            return None
        step = (psi - level) / d
        rho = rho - step
        if np.any(rho <= 0) or np.any(rho > 3 * eps):
            return None
        if np.max(np.abs(step)) < 1e-18 * eps:
            break
    return np.stack([c0 + rho * ct, rho * st], axis=1)

scale = (alpha / 2 * Rc * Rc * eps) ** 2                  # size of |grad psi|^2 on the level

def residual(x, MD, th):
    c, kappa, F2 = x[:-2], x[-2], x[-1]
    pts = curve(c, MD, th)
    if pts is None:
        return 1e3 * np.ones(len(th) + 2)
    R, z = pts[:, 0], pts[:, 1]
    _, pR, pz = evaluate(c, MD, R, z)
    r = (pR ** 2 + pz ** 2 - kappa * R ** 2 + F2) / scale
    pin = [float(evaluate(c, MD, Rin, 0.0)[0]), float(evaluate(c, MD, Rout, 0.0)[0])]
    return np.concatenate([r, 100 * np.array(pin, dtype=FT) / (alpha / 2 * Rc * Rc * eps * eps)])

def residual64(x, MD, th):
    return residual(np.asarray(x, dtype=FT), MD, th).astype(np.float64)

def refine(x, MD, th, sweeps=12):
    """Gauss-Newton with the residual in longdouble; the Jacobian by forward differences of the longdouble residual"""
    x = np.asarray(x, dtype=FT).copy()
    for it in range(sweeps):
        r = residual(x, MD, th)
        if it % 4 == 0:
            Jm = np.zeros((len(r), len(x)))
            for k in range(len(x)):
                h = FT(1e-10) * max(abs(x[k]), FT(1e-3))
                xk = x.copy()
                xk[k] += h
                Jm[:, k] = ((residual(xk, MD, th) - r) / h).astype(np.float64)
        dx = np.linalg.lstsq(Jm, -r.astype(np.float64), rcond=None)[0]
        xn = x + dx.astype(FT)
        if np.max(np.abs(residual(xn, MD, th))) >= np.max(np.abs(r)):
            break
        x = xn
    return x

prev = None
PI = FT(np.pi) + FT(1.2246467991473532e-16)        # pi to longdouble accuracy
fine = PI * (np.arange(600, dtype=FT) + half) / 600
for K in range(4, Kmax + 1, 2):
    MD = build(K)
    th = PI * (np.arange(3 * K + 12, dtype=FT) + half) / (3 * K + 12)
    if prev is None:
        tt = np.linspace(0, np.pi, 80)
        Rr, zz = Rc + eps * np.cos(tt), eps * np.sin(tt)
        A = np.array([evaluate(np.eye(K + 1)[k], MD, Rr, zz)[0] - alpha / 8 * Rr ** 4 for k in range(K + 1)]).T
        c0 = np.linalg.lstsq(A.astype(np.float64), (-alpha / 8 * Rr ** 4).astype(np.float64), rcond=None)[0]
        g2 = float((alpha / 2 * Rc * Rc * eps) ** 2)
        x0 = np.concatenate([c0, [2 * g2 / float(Rc) ** 2, g2]])
    else:
        x0 = np.concatenate([prev[:-2], np.zeros(K + 1 - (len(prev) - 2)), prev[-2:]]).astype(np.float64)
    sol = least_squares(residual64, x0, args=(MD, th), method="lm", xtol=1e-15, ftol=1e-15, gtol=1e-15,
                        max_nfev=20000)
    x = refine(sol.x, MD, th)
    rf = residual(x, MD, fine)
    c, kappa, F2 = x[:-2], x[-2], x[-1]
    k0 = int(np.argmax(np.abs(rf[:-2])))
    print("K=%2d  max relative residual on the level %.3e at %5.1f deg  pins %.1e %.1e  kappa=%.13f  F^2=%.13f"
          "  (status %d, %d evaluations)" %
          (K, np.max(np.abs(rf[:-2])), np.degrees(float(fine[k0])), rf[-2], rf[-1], kappa, F2, sol.status, sol.nfev),
          flush=True)
    prev = x

# independent check that the fitted psi solves 4 q psi_qq + 2 psi_w + 4 w psi_ww = alpha q (central differences in R, z)
rng = np.random.default_rng(1)
worst = 0.0
for _ in range(200):
    Rp = Rin + (Rout - Rin) * FT(rng.random()); zp = eps * FT(rng.random())
    h = FT(1e-5)
    f = lambda a, b: evaluate(c, MD, Rp + a, zp + b)[0]
    pRR = (f(h, 0) - 2 * f(0, 0) + f(-h, 0)) / h ** 2
    pzz = (f(0, h) - 2 * f(0, 0) + f(0, -h)) / h ** 2
    pR = (f(h, 0) - f(-h, 0)) / (2 * h)
    worst = max(worst, abs(float(pRR - pR / Rp + pzz - alpha * Rp ** 2)))
print("Grad-Shafranov defect |psi_RR - psi_R/R + psi_zz - alpha R^2| at 200 random points, by differences: %.2e" % worst)

# the last solution
print("residual profile (deg: relative residual):",
      "  ".join("%.2f: %.2e" % (np.degrees(float(fine[i])), rf[i]) for i in (0, 3, 16, 66, 150, 300, 450, 533, 583, 596, 599)))
pts = curve(c, MD, fine)
R, z = pts[:, 0], pts[:, 1]
print("level psi = 0: R in [%.6f, %.6f], z up to %.6f" % (R.min(), R.max(), z.max()))
print("kappa R^2 - F^2 on the level: min %.6e (must be > 0)" % np.min(kappa * R ** 2 - F2))
ax = minimize_scalar(lambda r: float(evaluate(c, MD, r, 0.0)[0]), bounds=(float(Rin), float(Rout)), method="bounded",
                     options={"xatol": 1e-14}).x
psi_ax = float(evaluate(c, MD, ax, 0.0)[0])
print("axis at R = %.10f, psi = %.10f; F^2 = %.6f > 0, so B is not zero on the axis" % (ax, psi_ax, F2))
rays = np.linspace(0, np.pi, 181).astype(FT)
ends = curve(c, MD, rays)
mono = True
for t, end in zip(rays, ends):
    lam = np.linspace(0, 1, 600)[1:].astype(FT)
    P = np.array([ax, 0.0], dtype=FT)[None, :] + lam[:, None] * (end - np.array([ax, 0.0], dtype=FT))[None, :]
    mono &= bool(np.all(np.diff(evaluate(c, MD, P[:, 0], P[:, 1])[0]) > 0))
print("psi increases along every ray from the axis to the level (nested closed levels):", mono)
for frac in (0.9, 0.75, 0.5, 0.25, 0.1, 0.0):
    if frac > 0:
        rho0 = np.sqrt(1 - frac) * eps
        lev = curve(c, MD, rays, centre=ax, level=frac * psi_ax, start=rho0)
    else:
        lev = ends
    _, pR, pz = evaluate(c, MD, lev[:, 0], lev[:, 1])
    B2 = (pR ** 2 + pz ** 2 + F2) / lev[:, 0] ** 2
    print("level psi = %.2f psi_axis: |B|^2 in [%.10f, %.10f], relative variation %.3e" %
          (frac, B2.min(), B2.max(), (B2.max() - B2.min()) / B2.mean()))
