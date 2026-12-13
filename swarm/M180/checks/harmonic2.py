"""M180 check (numerical): at the marginal amplitudes P* of flat_match.py the second harmonic (2m, 2k) of the
flat mode is not itself marginal. This is the genericity condition used in the heuristic argument for a
helically symmetric continuation (smooth.md 4.1): the forced second-order equation is then uniquely solvable.

For each case the axis-regular solution of Newcomb's equation for the mode (2, 2k) (xi ~ r near the axis) is
integrated to t = r_s - r = 0.02 and its log-derivative w = xi'/xi is compared with the flat branch of that mode
(integrated away from r_s as in flat_match.py). Marginal would mean w_axis = w_flat; non-marginal means the
growing branch dominates, w_axis > 0 > w_flat near r_s.
Rule, fixed before the run: "not marginal" iff at t = 0.05 and t = 0.03, w_axis > 0 and w_flat < 0. Exit 0 iff
both cases are not marginal.
"""
import sys
import numpy as np
from scipy.integrate import solve_ivp

r_s, EPS = 1.0, 1e-3


def gauss(r, r0, w):
    return np.exp(-((r - r0) / w) ** 2)


def make(name, m, k, P):
    def coeffs(r, h):
        G = gauss(r, 0.5, 0.12)
        if name == "pressure":      # base of the mode (1, -1): mu_s = 1
            mu, dmu = 1.0 + (r_s - r) ** 2, -2 * (r_s - r)
            pp = r * (0.02 * gauss(r, r_s, 0.25) + P * G)
        else:                        # base of the mode (1, -1/2): mu_s = 1/2
            mu = 0.5 - (r_s - r) ** 3 + P * r**2 * G
            dmu = 3 * (r_s - r) ** 2 + P * (2 * r * G - r**2 * 2 * (r - 0.5) / 0.12**2 * G)
            pp = 0.0
        dh = (-pp - 2 * h * (2 * r * mu**2 + r**2 * mu * dmu)) / (1 + r**2 * mu**2)
        Bz = np.sqrt(2 * h)
        F = Bz * (m * mu + k)
        dF = dh / Bz * (m * mu + k) + Bz * m * dmu
        K = k**2 * r**2 + m**2
        f = r**3 * F**2 / K
        df = (3 * r**2 * F**2 + 2 * r**3 * F * dF) / K - r**3 * F**2 * 2 * k**2 * r / K**2
        g = (2 * k**2 * r**2 * pp / K + (K - 1) / K * r * F**2
             + 2 * k**2 * r**3 / K**2 * Bz * (k - m * mu) * F)
        return dh, f, df, g

    def rhs(r, y):
        h, xi, dxi = y
        dh, f, df, g = coeffs(r, h)
        return [dh, dxi, (g * xi - df * dxi) / f]

    return coeffs, rhs


ok = True
for name, k1, P, t0 in (("pressure", -1.0, -1.863748697283, 0.012), ("force-free", -0.5, -14.828180753081, 0.004)):
    m, k = 2.0, 2 * k1
    coeffs, rhs = make(name, m, k, P)
    fwd = solve_ivp(rhs, (EPS, r_s - 0.02), [0.5, EPS, 1.0], method="DOP853", rtol=1e-11, atol=1e-300,
                    dense_output=True, max_step=2e-3)
    r0 = r_s - t0
    h0 = solve_ivp(lambda r, y: [coeffs(r, y[0])[0]], (EPS, r0), [0.5], method="DOP853", rtol=1e-12, atol=1e-15).y[0, -1]
    _, f, _, g = coeffs(r0, h0)
    bwd = solve_ivp(rhs, (r0, r_s - 0.31), [h0, 1.0, -np.sqrt(g / f)], method="DOP853", rtol=1e-11, atol=1e-300,
                    dense_output=True, max_step=2e-3)
    print(f"== case {name}: second harmonic (2, {k:g}) at P* = {P}")
    print("     t        w_axis          w_flat")
    case_ok = True
    for t in (0.30, 0.20, 0.10, 0.05, 0.03):
        _, x, dx = fwd.sol(r_s - t)
        _, xb, dxb = bwd.sol(r_s - t)
        print(f"   {t:5.2f}  {dx / x:+13.6f}  {dxb / xb:+13.6f}")
        if t in (0.05, 0.03):
            case_ok &= (dx / x > 0) and (dxb / xb < 0)
    print("   second harmonic not marginal:", case_ok)
    ok &= case_ok
print("RESULT:", "second harmonics are not marginal at P* in both cases" if ok else "rule not met")
sys.exit(0 if ok else 1)
