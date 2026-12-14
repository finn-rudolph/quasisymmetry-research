"""T1: finite-return members (iota = j/q) of the paraboloidal exact vacuum family. Necessary condition (A) of the brief
for a nonresonant angular QS torus with section circle Gamma, for ANY filling: every A_g(a) = int_0^{q turns} g(F) dPhi
is constant on Gamma, and so are max F and min F along the line. Gamma is P-invariant and encloses the axis.

For every level curve of T = A_{1/F} around the axis the script prints the variation of the other functionals on it.
Float64, DOP853 rtol 1e-12.  Usage: web_test1.py ratio j q [nrho ntheta rho_max]
"""
import sys
import numpy as np
from multiprocessing import Pool
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from web import Parab

GF = (lambda F: 1.0 / F, lambda F: F, np.log, lambda F: F * F)
GN = ("T=int dPhi/F", "int F dPhi", "int log F dPhi", "int F^2 dPhi")
NS = 720  # samples of F per turn for extrema

_fld = None
_q = None


def tune_u0(ratio, j, q, v0, delta):
    """u0 with iota = j/q for general (v0, delta): root of the angle advance of a point near the axis after q turns."""
    from scipy.optimize import brentq

    def adv(u0):
        fld = Parab(ratio, u0, v0, delta)
        r = 0.02 / fld.kappa
        sol = solve_ivp(fld.rhs, [0.0, 2 * np.pi * q], [u0 + r, v0, 0.0], method='DOP853', rtol=1e-12, atol=1e-14)
        du, dv = sol.y[0][-1] - u0, (sol.y[1][-1] - v0) / np.sqrt(fld.k)
        return np.arctan2(dv, du)
    c = q / (j * np.cosh(np.pi / ratio))
    ug = np.arccosh(c)  # value for v0 = delta = 0
    return brentq(adv, ug - 0.12, ug + 0.12, xtol=1e-14)


def init(ratio, j, q, v0=0.0, delta=0.0, u0=None):
    global _fld, _q
    if u0 is None:
        c = q / (j * np.cosh(np.pi / ratio))
        u0 = np.arccosh(c)
    _fld = Parab(ratio, u0, v0, delta)
    _q = q


def line(a):
    u, v = a
    fld, q = _fld, _q
    y0 = [u, v, 0.0] + [0.0] * len(GF)
    te = np.linspace(0.0, 2 * np.pi * q, NS * q + 1)
    try:
        sol = solve_ivp(lambda z, y: fld.rhs(z, y, GF), [0.0, 2 * np.pi * q], y0, method='DOP853', rtol=1e-12,
                        atol=1e-14, t_eval=te)
    except Exception:
        return None
    if not sol.success or sol.y.shape[1] != te.size:
        return None
    y = sol.y
    Fs = fld.F(y[0], y[1], te)[:-1]
    # refined extrema by a parabola through the three samples around each discrete extremum
    def refine(i, sign):
        f0, f1, f2 = Fs[i - 1], Fs[i], Fs[(i + 1) % Fs.size]
        den = f0 - 2 * f1 + f2
        return f1 if den == 0 else f1 - (f2 - f0) ** 2 / (8 * den)
    imx, imn = int(np.argmax(Fs)), int(np.argmin(Fs))
    close = np.hypot(y[0][-1] - u, y[1][-1] - v)
    return [close, y[2][-1]] + [y[3 + i][-1] for i in range(len(GF))] + [refine(imx, 1), refine(imn, -1)]


if __name__ == '__main__':
    ratio, j, q = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    nrho = int(sys.argv[4]) if len(sys.argv) > 4 else 36
    nth = int(sys.argv[5]) if len(sys.argv) > 5 else 48
    rho_max = float(sys.argv[6]) if len(sys.argv) > 6 else 1.2
    v0 = float(sys.argv[7]) if len(sys.argv) > 7 else 0.0
    delta = float(sys.argv[8]) if len(sys.argv) > 8 else 0.0
    u0 = tune_u0(ratio, j, q, v0, delta) if (v0 != 0.0 or delta != 0.0) else None
    init(ratio, j, q, v0, delta, u0)
    fld = _fld
    print(f"== paraboloidal member K'/K={ratio}, iota={j}/{q}: m={fld.m:.10f} k={fld.k:.8f} kappa={fld.kappa:.8f} "
          f"u0={fld.u0:.10f} v0={v0} delta={delta}; grid {nrho} x {nth}, rho_max={rho_max}")
    # elliptical polar grid adapted to the label near the axis: x = kappa (u-u0) = rho cos th, y = kappa v = sqrt(k) rho sin th
    rhos = rho_max * (np.arange(nrho) + 1) / nrho
    ths = 2 * np.pi * np.arange(nth) / nth
    pts = [(fld.u0 + r * np.cos(t) / fld.kappa, fld.v0 + np.sqrt(fld.k) * r * np.sin(t) / fld.kappa) for r in rhos for t in ths]
    bad_dom = [p for p in pts if p[0] <= abs(p[1])]
    if bad_dom:
        print(f"STOP: {len(bad_dom)} grid points outside u > |v|; reduce rho_max")
        sys.exit(3)
    with Pool(4, initializer=init, initargs=(ratio, j, q, v0, delta, fld.u0)) as pool:
        res = pool.map(line, pts, chunksize=8)
    if any(r is None for r in res):
        print(f"STOP: {sum(r is None for r in res)} lines failed to integrate; reduce rho_max")
        sys.exit(3)
    R = np.array(res).reshape(nrho, nth, -1)
    print(f"   max |P^q a - a| over grid: {R[:, :, 0].max():.2e};  Phi advance / (q dPhi_turn) - 1: "
          f"{np.abs(R[:, :, 1] / (q * fld.dPhi_turn) - 1).max():.1e}")
    psi = np.array([fld.psi(p[0], p[1], 0.0) for p in pts]).reshape(nrho, nth)
    names = list(GN) + ["max F on line", "min F on line"]
    Q = R[:, :, 2:]
    # are the functionals functions of the label psi alone? variation over theta at fixed rho, after removing the psi dependence
    print("   variation over the grid:")
    for i, nm in enumerate(names):
        print(f"     {nm:16s} range [{Q[:, :, i].min():.8g}, {Q[:, :, i].max():.8g}]")
    T = Q[:, :, 0]
    mono = np.all(np.diff(T, axis=0) > 0) or np.all(np.diff(T, axis=0) < 0)
    print(f"   T strictly monotone in rho on every ray: {mono}")
    if not mono:
        dT = np.diff(T, axis=0)
        print(f"   (sign changes of dT/drho on {int(np.sum(np.any(dT > 0, axis=0) & np.any(dT < 0, axis=0)))} rays)")
    # level curves of T: for levels inside the common range of all rays
    lo = max(T[:, k].min() for k in range(nth))
    hi = min(T[:, k].max() for k in range(nth))
    print(f"   common T range over rays: [{lo:.8g}, {hi:.8g}]")
    if mono and hi > lo:
        levels = lo + (hi - lo) * (np.arange(12) + 0.5) / 12
        print("   on the level curve T = c (around the axis). Integral functionals: (max-min over the curve)/|mean|.")
        print("   Extrema: (max-min over the curve)/amp, amp = mean(max F) - mean(min F) on the curve. Last: label psi, (max-min)/mean.")
        print("     c            rho_min  rho_max  " + "  ".join(f"{n[:14]:>14s}" for n in names[1:]) + "   psi        worst")
        comb = []
        for c in levels:
            rc = np.empty(nth)
            vals = np.empty((nth, len(names)))
            pv = np.empty(nth)
            for k in range(nth):
                order = np.argsort(T[:, k])
                rc[k] = CubicSpline(T[order, k], rhos[order])(c)
                for i in range(len(names)):
                    vals[k, i] = CubicSpline(rhos, Q[:, k, i])(rc[k])
                pv[k] = CubicSpline(rhos, psi[:, k])(rc[k])
            amp = vals[:, 4].mean() - vals[:, 5].mean()
            var = np.ptp(vals, axis=0) / np.abs(vals.mean(axis=0))
            var[4] = np.ptp(vals[:, 4]) / amp
            var[5] = np.ptp(vals[:, 5]) / amp
            comb.append((var[1:].max(), var[1:].max() / rc.mean()))
            print(f"     {c:.8f}  {rc.min():.4f}  {rc.max():.4f}  " + "  ".join(f"{x:14.3e}" for x in var[1:]) +
                  f"   {np.ptp(pv) / pv.mean():.3e}  {var[1:].max():.3e}")
        print(f"   RESULT: min over the tested T-levels of the worst relative variation = {min(c[0] for c in comb):.3e} "
              f"(a candidate section needs 0; interpolation error ~1e-6)")
        print(f"   RESULT: worst variation / mean rho, min and max over levels: {min(c[1] for c in comb):.3e}, "
              f"{max(c[1] for c in comb):.3e} (bounded below: the variation vanishes only at the axis)")
    # the same on the label tori psi = const of the displayed foliation
    lo, hi = max(psi[:, k].min() for k in range(nth)), min(psi[:, k].max() for k in range(nth))
    levels = lo + (hi - lo) * (np.arange(8) + 0.5) / 8
    print("   on the label curves psi = c (same normalization):")
    print("     c            " + "  ".join(f"{n[:14]:>14s}" for n in names))
    for c in levels:
        vals = np.empty((nth, len(names)))
        for k in range(nth):
            rc = CubicSpline(psi[:, k], rhos)(c)
            for i in range(len(names)):
                vals[k, i] = CubicSpline(rhos, Q[:, k, i])(rc)
        amp = vals[:, 4].mean() - vals[:, 5].mean()
        var = np.ptp(vals, axis=0) / np.abs(vals.mean(axis=0))
        var[4] = np.ptp(vals[:, 4]) / amp
        var[5] = np.ptp(vals[:, 5]) / amp
        print(f"     {c:.8f}  " + "  ".join(f"{x:14.3e}" for x in var))
    sys.exit(0)
