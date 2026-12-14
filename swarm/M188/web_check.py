"""Sanity checks of web.py: metric of the position map, div B = 0 and curl B = 0 in the curvilinear chart, conservation
of the label, the stated transform, and closure at a rational member. Float64."""
import sys
import numpy as np
from scipy.integrate import solve_ivp
from web import Parab

rng = np.random.default_rng(1)


def fd(fun, a, i, h=1e-4):
    def sh(s):
        b = list(a)
        b[i] += s
        return fun(*b)
    return (8.0 * (sh(h) - sh(-h)) - (sh(2 * h) - sh(-2 * h))) / (12.0 * h)


def checks(fld, label):
    print(f"== {label}: m={fld.m:.10f} k={fld.k:.8f} K={fld.K:.8f} K'={fld.Kp:.8f} kappa={fld.kappa:.8f} "
          f"u0={fld.u0:.8f} iota_formula={fld.iota_formula:.10f}")
    # metric, divergence and curl at random points near the axis
    worst = dict(metric=0.0, div=0.0, curl=0.0)
    for _ in range(20):
        a = [fld.u0 + 0.15 * rng.uniform(-1, 1), 0.15 * rng.uniform(-1, 1), rng.uniform(0, 2 * np.pi)]
        P, E, D = fld.geom(*a)
        Xd = [fd(fld.X, a, i) for i in range(3)]
        g = np.array([[Xd[i] @ Xd[j] for j in range(3)] for i in range(3)])
        gref = np.array([[P * P, P * E, 0], [P * E, P * P, 0], [0, 0, D]])
        worst['metric'] = max(worst['metric'], np.abs(g - gref).max())
        # div: d_i (sqrt g B^i), sqrt g = P D
        def flux(i):
            def f(u, v, z):
                c = fld.contra(u, v, z)
                PP, EE, DD = fld.geom(u, v, z)
                return PP * DD * c[i]
            return f
        div = sum(fd(flux(i), a, i) for i in range(3)) / (P * D)
        worst['div'] = max(worst['div'], abs(div))
        # curl: covariant components are (b, e, A); check d_i B_j - d_j B_i
        cov = lambda i: (lambda u, v, z: fld.profiles(u, v, z)[i])
        c1 = fd(cov(1), a, 0) - fd(cov(0), a, 1)
        c2 = fd(cov(2), a, 0) - fd(cov(0), a, 2)
        c3 = fd(cov(2), a, 1) - fd(cov(1), a, 2)
        worst['curl'] = max(worst['curl'], abs(c1), abs(c2), abs(c3))
    print("   max |metric - (em_metric)| %.2e, max |div B| %.2e, max |curl B|_cov %.2e" % (worst['metric'], worst['div'], worst['curl']))


def trace(fld, u, v, turns, rtol=1e-12):
    sol = solve_ivp(fld.rhs, [0.0, 2 * np.pi * turns], [u, v, 0.0], method='DOP853', rtol=rtol, atol=1e-14,
                    dense_output=False, t_eval=2 * np.pi * np.arange(turns + 1))
    return sol.y


def rotation(fld, r, turns=400):
    y = trace(fld, fld.u0 + r, fld.v0, turns)
    # rotation number in the plane (u - u0, v) from the unwrapped polar angle; P is conjugate to a rotation
    ang = np.unwrap(np.arctan2(y[1] - fld.v0, y[0] - fld.u0))
    psi = fld.psi(y[0], y[1], 0.0)
    return (ang[-1] - ang[0]) / (2 * np.pi * turns), np.ptp(psi) / psi[0], (y[2][-1] / turns) / fld.dPhi_turn


if __name__ == '__main__':
    # reference member of the paper: iota = 1/sqrt 5
    u0 = np.arccosh(np.sqrt(5.0) / np.cosh(2 * np.pi / 5))
    ref = Parab(2.5, u0)
    checks(ref, "paper member iota=1/sqrt5")
    for r in (0.05, 0.15, 0.3):
        rot, dpsi, dphi = rotation(ref, r)
        print(f"   r={r}: rotation number {rot:+.8f} (1/sqrt5={1/np.sqrt(5):.8f}), rel. label drift {dpsi:.1e}, "
              f"Phi per turn / (4 pi N/(kappa k)) = {dphi:.12f}")
    # rational members
    for ratio, j, q in ((2.5, 1, 3), (2.5, 2, 5), (2.5, 1, 2), (4.0, 1, 2), (4.0, 2, 3)):
        c = q / (j * np.cosh(np.pi / ratio))
        if c <= 1:
            print(f"ratio {ratio}, iota {j}/{q}: not attainable")
            continue
        fld = Parab(ratio, np.arccosh(c))
        checks(fld, f"K'/K={ratio}, iota={j}/{q}")
        for r in (0.05, 0.15, 0.3):
            for th in (0.3, 2.0):
                a = (fld.u0 + r * np.cos(th), r * np.sin(th))
                if a[0] <= abs(a[1]):
                    continue
                y = trace(fld, a[0], a[1], q)
                print(f"   r={r} th={th}: |P^q a - a| = {np.hypot(y[0][-1]-a[0], y[1][-1]-a[1]):.2e}, "
                      f"|P a - a| = {np.hypot(y[0][1]-a[0], y[1][1]-a[1]):.2e}")
    sys.exit(0)
