"""M180 check (numerical, first order, periodic cylinder): the axis-regular marginal solution of Newcomb's
equation is the flat branch at the degenerate resonance r_s. Matching test, two cases.

The flat (recessive) branch at the irregular singular point r_s is computed independently of the axis: integrate
Newcomb's equation from t0 = r_s - r close to r_s towards smaller r. In that direction the flat branch is the
dominant one, so any start converges to it; two different starts (A: Liouville-Green log-derivative, B: half of
it) are used to show this. The axis-regular solution is shot from r = 1e-3 and the parameter P is bisected on the
sign of its growing part, as in flat_mode.py / flat_mode_ff.py.

Cases (m = 1, r_s = 1):
  pressure   : k = -1,   mu = 1 + (1-r)^2,                    p0' = r[0.02 G(r;1,.25) + P G(r;.5,.12)]  (double zero of F)
  force-free : k = -0.5, mu = 0.5 - (1-r)^3 + P r^2 G(r;.5,.12), p0' = 0                                 (triple zero of F)

Verdict rule, fixed before the first run of this script: PASS iff in both cases, at t = 0.10 and t = 0.05,
  |w_axis / w_A - 1| < 1e-4   and   |w_A / w_B - 1| < 1e-6,      w = xi'/xi,
where w_axis belongs to the axis-regular solution at the bisected P*, and w_A, w_B to the two integrations from
r_s. Exit 0 on PASS, 1 otherwise. Evidence level: numerical.
"""
import sys
import numpy as np
from scipy.integrate import solve_ivp

m, r_s, EPS = 1.0, 1.0, 1e-3


def gauss(r, r0, w):
    return np.exp(-((r - r0) / w) ** 2)


class Case:
    def __init__(self, name, k, bracket, t_bis, t0):
        self.name, self.k, self.bracket, self.t_bis, self.t0 = name, k, bracket, t_bis, t0
        self.mu_s = -k / m

    def twist_pp(self, r, P):
        G = gauss(r, 0.5, 0.12)
        if self.name == "pressure":
            mu = self.mu_s + (r_s - r) ** 2
            dmu = -2 * (r_s - r)
            pp = r * (0.02 * gauss(r, r_s, 0.25) + P * G)
        else:
            mu = self.mu_s - (r_s - r) ** 3 + P * r**2 * G
            dmu = 3 * (r_s - r) ** 2 + P * (2 * r * G - r**2 * 2 * (r - 0.5) / 0.12**2 * G)
            pp = 0.0
        return mu, dmu, pp

    def coeffs(self, r, h, P):
        k = self.k
        mu, dmu, pp = self.twist_pp(r, P)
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

    def rhs(self, r, y, P):
        h, xi, dxi = y
        dh, f, df, g = self.coeffs(r, h, P)
        return [dh, dxi, (g * xi - df * dxi) / f]

    def forward(self, P, r_end, dense=False):
        return solve_ivp(self.rhs, (EPS, r_end), [0.5, 1.0, 0.0], args=(P,), method="DOP853",
                         rtol=1e-12, atol=1e-15, dense_output=dense, max_step=2e-3)

    def end_sign(self, P):
        sol = self.forward(P, r_s - self.t_bis)
        assert sol.success and np.min(sol.y[0]) > 0
        return float(np.sign(sol.y[1, -1]))

    def backward(self, P, h0, w0, r_stop):
        r0 = r_s - self.t0
        return solve_ivp(self.rhs, (r0, r_stop), [h0, 1.0, w0], args=(P,), method="DOP853",
                         rtol=1e-12, atol=1e-300, dense_output=True, max_step=2e-3)


cases = [Case("pressure", -1.0, (-2.0, -1.5), 0.015, 0.012), Case("force-free", -0.5, (-15.0, -14.5), 0.005, 0.004)]
all_ok = True
for c in cases:
    lo, hi = c.bracket
    s_lo, s_hi = c.end_sign(lo), c.end_sign(hi)
    print(f"== case {c.name}: mode (1, {c.k:g}); end signs at the bracket {lo}, {hi}: {s_lo:+.0f}, {s_hi:+.0f}")
    if s_lo * s_hi >= 0:
        print("   no sign change in the bracket")
        all_ok = False
        continue
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if c.end_sign(mid) == s_lo:
            lo = mid
        else:
            hi = mid
    P = 0.5 * (lo + hi)
    fwd = c.forward(P, r_s - c.t_bis, dense=True)
    r0 = r_s - c.t0
    base = solve_ivp(lambda r, y: [c.coeffs(r, y[0], P)[0]], (EPS, r0), [0.5], method="DOP853", rtol=1e-12, atol=1e-15)
    h0 = base.y[0, -1]
    _, f, _, g = c.coeffs(r0, h0, P)
    d = 1e-6
    hm = solve_ivp(lambda r, y: [c.coeffs(r, y[0], P)[0]], (r0, r0 - d), [h0], rtol=1e-12, atol=1e-15).y[0, -1]
    _, f1, _, g1 = c.coeffs(r0 - d, hm, P)
    w_lg = -np.sqrt(g / f) - (np.log(f * g) - np.log(f1 * g1)) / d / 4
    bA = c.backward(P, h0, w_lg, r_s - 0.31)
    bB = c.backward(P, h0, 0.5 * w_lg, r_s - 0.31)
    print(f"   P* = {P:.12f}; flat branch started at t0 = {c.t0} with w = {w_lg:.2f} (A) and {0.5 * w_lg:.2f} (B)")
    print("     t        w_axis          w_A             w_B          w_axis/w_A - 1   w_A/w_B - 1    |xi_A(t)/xi_A(0.30)|")
    xa30 = bA.sol(r_s - 0.30)[1]
    ok = True
    for t in (0.30, 0.20, 0.10, 0.05, 0.03, 0.02):
        r = r_s - t
        _, x, dx = fwd.sol(r)
        _, xA, dxA = bA.sol(r)
        _, xB, dxB = bB.sol(r)
        w, wA, wB = dx / x, dxA / xA, dxB / xB
        e1, e2 = w / wA - 1, wA / wB - 1
        print(f"   {t:5.2f}  {w:+13.6f}  {wA:+13.6f}  {wB:+13.6f}     {e1:+.2e}       {e2:+.2e}      {abs(xA / xa30):.3e}")
        if t in (0.10, 0.05):
            ok &= abs(e1) < 1e-4 and abs(e2) < 1e-6
    xa0 = abs(1.0 / xa30)
    print(f"   |xi_A(t0)/xi_A(0.30)| = {xa0:.3e} (decay of the flat branch from t = 0.30 to t0 = {c.t0})")
    print("   case verdict:", "PASS" if ok else "FAIL")
    all_ok &= ok
print("VERDICT:", "PASS (in both cases the axis-regular marginal solution is the flat branch)" if all_ok else "FAIL")
sys.exit(0 if all_ok else 1)
