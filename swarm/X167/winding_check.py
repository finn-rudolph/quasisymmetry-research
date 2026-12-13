"""Numerical audit of winding.md (4)-(6).

Direct surface tensor derivatives are taken in the orthonormal frame rotating
by the actual reference azimuth. The calculation is repeated at a displaced
meridian with D,D' nonzero, so nu=-D'+zeta Q D tests the cross term too.
"""
import sys

import numpy as np
from scipy.optimize import brentq

from rates_check import parametric, surface_jets


def test(n, numerator, denominator, decreasing=False):
    advance = numerator / denominator
    # Reflection in the middle of the right edge acts on polygon time as
    # theta - pi/4 -> -(theta - pi/4).
    theta = np.arange(n) * (2 * np.pi / n) - np.pi/4
    u = 1 + 0.01*np.cos(5*theta) + 0.01*np.cos(2*theta)
    outer = 9 if decreasing else 4.5
    bounds = (5.2, 6.9) if decreasing else (3.35, 4.3)

    def state(tip, pressure):
        curve = parametric(n, 0.036, tip, outer)
        return surface_jets(*curve, u, pressure, advance)

    def mean(tip):
        return state(tip, 0)[0].real

    tip = brentq(mean, *bounds, xtol=1e-14)
    d0 = state(tip, 0)[1].real
    d1 = state(tip, 1)[1].real
    pressure = d0 / (d0-d1)
    print(f"n={n} right={outer} q={numerator}/{denominator} tip={tip:.10g} P={pressure:.10g}")
    ok = (pressure < 0 if decreasing else pressure > 0) and abs(d0-d1) > 1e-5
    for shift in (0, 0.06):
        D, Dp, balance, predicted, current, waveform, pair = state(tip+shift, pressure)
        m = denominator
        ks = (0, m, -m, 2*m, -3*m)
        rows = {k: pair(k) for k in ks}
        nu_err = max(abs(nu-predicted) for nu, _ in rows.values())
        # For the shifted state the second pairing is ell(LG-G'), not omega.
        # It is still an even quadratic polynomial.
        A0 = rows[0][1].real
        A2 = (rows[m][1].real-A0) / m**2
        quadratic_error = max(
            abs(rows[k][1]-A0-A2*k**2)/(1+abs(rows[k][1])) for k in ks)
        print(f"  shift={shift:.2f} D={D.real:+.4g} D'={Dp.real:+.4g} "
              f"|E-HD|={abs(balance):.2g} |C+I'/b|={abs(current):.2g}")
        print(f"  nu(0)={rows[0][0].real:+.9g} max abs error={nu_err:.2g} "
              f"A0={A0:.8g} A2={A2:.8g} max scaled quadratic error={quadratic_error:.2g}")
        ok = (ok and nu_err < 1e-8 and quadratic_error < 1e-8
              and abs(balance) < 1e-9 and abs(current) < 1e-9)
        if shift == 0:
            ok = ok and abs(D) < 1e-9 and abs(Dp) < 1e-9
            ok = ok and waveform.real < 0
            ok = ok and (A2 > 0 if decreasing else A0 < 0 and A2 < 0)
        else:
            ok = ok and abs(D) > 1e-6 and abs(predicted + Dp) > 1e-6
    return ok


if __name__ == "__main__":
    ok = True
    for resolution in (2048, 4096):
        for a, m in ((1, 5), (2, 27), (1, 64)):
            ok = test(resolution, a, m) and ok
    for resolution in (4096, 8192):
        for a, m in ((2, 27), (1, 64)):
            ok = test(resolution, a, m, decreasing=True) and ok
    if not ok:
        print("outside comparison tolerance")
        sys.exit(3)
    print("all comparisons passed")
