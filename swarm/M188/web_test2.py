"""T2: infinite-return members (constant irrational or sheared transform) of the exact vacuum family of
refs/vacuum_nested_surfaces.tex. Here the tori are the label tori psi = const.

Test. On a torus with nonresonant angular QS, F = |B|^2 = f(M alpha + (M iota - N) t) along every line, with f
real analytic and periodic. Hence the local maxima of F along a line take only the finitely many critical values of f,
and likewise the local minima. The script follows one line per torus for many turns and prints the spread of the
local-maximum and local-minimum values of F, and the number of distinct values at tolerance 1e-6 (relative to the
range of F on the line). A spread bounded away from zero excludes nonresonant QS on that torus.

Float64, DOP853 rtol 1e-12.  Usage: web_test2.py member [turns nrho rho_max]
members: p5 (paraboloidal, iota = 1/sqrt 5), p:<ratio>:<u0>, eref (ellipsoidal reference, k = m_g = 1/2),
         e7 (ellipsoidal, iota_0 = sqrt 2/7)
"""
import sys
import numpy as np
from multiprocessing import Pool
from scipy.integrate import solve_ivp
from scipy.special import ellipkinc, ellipj
from scipy.optimize import brentq
from web import Parab, Ellip

NS = 720


def member(name):
    if name == 'p5':
        return Parab(2.5, np.arccosh(np.sqrt(5.0) / np.cosh(2 * np.pi / 5)))
    if name.startswith('p:'):
        _, ratio, u0 = name.split(':')
        return Parab(float(ratio), float(u0))
    if name == 'eref':
        u0 = 2.0 * ellipkinc(np.pi / 4, 0.5)
        return Ellip(0.5, 0.25, u0, u0)
    if name == 'e7':
        k = 3.0 - 2.0 * np.sqrt(2.0)
        mg = k * k
        lam0 = 21.0 * np.sqrt(2.0) - 28.0
        # sn^-2(u0/2 | m_g) = lam0
        from scipy.special import ellipk
        u0 = 2.0 * brentq(lambda w: ellipj(w, mg)[0] ** (-2) - lam0, 1e-6, ellipk(mg) - 1e-9)
        return Ellip(mg, k * k, u0, u0)
    raise SystemExit("unknown member")


_fld = None
_turns = None


def init(name, turns):
    global _fld, _turns
    _fld = member(name)
    _turns = turns


def line(rho):
    fld, turns = _fld, _turns
    u = fld.u0 + rho / fld.kappa
    v = fld.v0
    te = np.linspace(0.0, fld.L * turns, NS * turns + 1)
    try:
        sol = solve_ivp(fld.rhs, [0.0, fld.L * turns], [u, v, 0.0], method='DOP853', rtol=1e-12, atol=1e-14, t_eval=te)
    except Exception:
        return None
    if not sol.success or sol.y.shape[1] != te.size:
        return None
    y = sol.y
    Fs = fld.F(y[0], y[1], te)
    psi = fld.psi(y[0], y[1], te)
    # rotation number from returns to zeta = 0 mod L (polar angle about the axis in scaled coordinates)
    # winding of the line about the axis (u0, v0), tracked continuously in zeta (no aliasing)
    ang = np.unwrap(np.arctan2((y[1] - fld.v0) / np.sqrt(fld.k), y[0] - fld.u0))
    rot = (ang[-1] - ang[0]) / (2 * np.pi * turns)
    mid = Fs[1:-1]
    imax = np.where((mid > Fs[:-2]) & (mid >= Fs[2:]))[0] + 1
    imin = np.where((mid < Fs[:-2]) & (mid <= Fs[2:]))[0] + 1

    def refine(i):
        f0, f1, f2 = Fs[i - 1], Fs[i], Fs[i + 1]
        den = f0 - 2 * f1 + f2
        return f1 - (f2 - f0) ** 2 / (8 * den)
    vmax = np.sort(refine(imax))
    vmin = np.sort(refine(imin))
    rngF = Fs.max() - Fs.min()

    def ndist(vals):
        return 1 + int(np.sum(np.diff(vals) > 1e-6 * rngF)) if vals.size else 0
    return [rho, psi[0], np.ptp(psi) / psi[0], rot, Fs.min(), Fs.max(), vmax.size, np.ptp(vmax) / rngF, ndist(vmax),
            vmin.size, np.ptp(vmin) / rngF, ndist(vmin), y[2][-1] / (turns * fld.dPhi_turn) - 1.0]


if __name__ == '__main__':
    name = sys.argv[1]
    turns = int(sys.argv[2]) if len(sys.argv) > 2 else 120
    nrho = int(sys.argv[3]) if len(sys.argv) > 3 else 24
    rho_max = float(sys.argv[4]) if len(sys.argv) > 4 else 1.2
    fld = member(name)
    print(f"== member {name}: {type(fld).__name__}, m={fld.m:.10f} k={fld.k:.8f} kappa={fld.kappa:.8f} u0={fld.u0:.8f} "
          f"v0={fld.v0:.8f} L={fld.L:.8f}; {turns} turns per line, rho = kappa (u-u0) at v = v0, zeta = 0")
    # transcription checks: metric of the position map and div B at a few points near the axis
    rng = np.random.default_rng(2)

    def fd(fun, a, i, h=1e-4):
        def sh(s):
            b = list(a)
            b[i] += s
            return fun(*b)
        return (8.0 * (sh(h) - sh(-h)) - (sh(2 * h) - sh(-2 * h))) / (12.0 * h)
    wm = wd = 0.0
    for _ in range(12):
        a = [fld.u0 + 0.1 * rng.uniform(-1, 1), fld.v0 + 0.1 * rng.uniform(-1, 1), rng.uniform(0, fld.L)]
        P, E, D = fld.geom(*a)
        Xd = [fd(fld.X, a, i) for i in range(3)]
        g = np.array([[Xd[i] @ Xd[j] for j in range(3)] for i in range(3)])
        wm = max(wm, np.abs(g - np.array([[P * P, P * E, 0], [P * E, P * P, 0], [0, 0, D]])).max() / (P * P))

        def flux(i):
            def f(u, v, z):
                PP, EE, DD = fld.geom(u, v, z)
                return PP * DD * fld.contra(u, v, z)[i]
            return f
        wd = max(wd, abs(sum(fd(flux(i), a, i) for i in range(3)) / (P * D)))
    print(f"   transcription: max rel. |metric - (em_metric)| {wm:.2e}, max |div B| {wd:.2e}")
    rhos = rho_max * (np.arange(nrho) + 1) / nrho
    with Pool(4, initializer=init, initargs=(name, turns)) as pool:
        res = pool.map(line, list(rhos), chunksize=1)
    print("   rho      psi          label drift  rot.number   Fmin       Fmax       #max  spread(max)  distinct  "
          "#min  spread(min)  distinct  Phi/turn-1")
    ok = [r for r in res if r is not None and r[2] < 1e-8]
    for r in res:
        if r is None:
            print("   (line failed to integrate: outside the regular domain)")
            continue
        flag = "" if r[2] < 1e-8 else "  <- label not conserved: outside the nested region, ignored"
        print("   %.4f  %.8f  %.1e      %+.7f  %.5f  %.5f  %4d  %.4e   %4d    %4d  %.4e   %4d    %.1e%s" % tuple(r + [flag]))
    if ok:
        A = np.array(ok)
        print(f"   over the {len(ok)} label-conserving tori: min spread of local maxima {A[:, 7].min():.3e}, "
              f"min spread of local minima {A[:, 10].min():.3e}, min of the larger of the two {np.maximum(A[:, 7], A[:, 10]).min():.3e}; "
              f"rotation number range [{A[:, 3].min():+.6f}, {A[:, 3].max():+.6f}]")
    sys.exit(0)
