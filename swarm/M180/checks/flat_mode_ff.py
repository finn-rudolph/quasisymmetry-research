"""M180 check (numerical, first order, periodic cylinder): force-free base, flat one-sided first variation at a
resonance where the twist is stationary to second order.

Base: B0 = (0, r mu Bz, Bz)(r), p0' = 0 (so curl B0 = lambda(r) B0 with variable lambda),
    mu(r) = mu_s - kappa (r_s - r)^3 + P r^2 G(r; r_in, w_in),   G Gaussian, mu_s = -k/m.
The mode (m, k) has F = k.B0 = Bz (m mu + k), with a triple zero at r_s (mu' = mu'' = 0 there). The base is valid
for the mode only if m mu + k < 0 on (0, r_s) (no other resonance); other P are marked x.
Bz from radial balance: (h (1 + r^2 mu^2))' = -2 h r mu^2, h = Bz^2/2, h(0) = 1/2.

Newcomb's equation (f xi')' = g xi (exact reduction: newcomb.py). With p0' = 0, near r_s: g/f ~ 4 k^3 Bz /
(r^2 k0^2 F), of the sign of k (m mu + k). Here k < 0 and m mu + k < 0 inside, so g/f > 0 and the equation has an
irregular singular point with a flat branch  xi_dec ~ (f g)^(-1/4) exp(-S),  S = int sqrt(g/f) ~ 2 sqrt(c/t),
t = r_s - r. (With a double zero the point would be regular singular: no flat branch; smooth.md, Prop. X1.)

The script shoots the solution regular at the axis (m = 1: xi(0) = 1, xi'(0) = 0), scans P, bisects on the sign
of the growing part, and compares xi'/xi of the marginal solution with the Liouville-Green value
-sqrt(g/f) - (f g)'/(4 f g) of the flat branch.

History. First run: k = -1, P in [-60, 0.4], rule "window 0.04 <= t <= 0.16, below 2 % at t = 0.04, fall > 1e2
from t = 0.30 to 0.04": no sign change in the scan, verdict FAIL (no marginal value in that family). The
exploration explore_ff.py then showed sign changes for k = -0.2 (P between -2 and -5), k = -0.5 (between -10 and
-20) and k = -1 (between -80 and -160). This version uses k = -0.5. Its exponent c is smaller, so the
asymptotic window lies at smaller t.

Verdict rule for this version, fixed before running it: PASS iff a sign change is found and, on
0.01 <= t <= 0.08, the relative deviation of xi'/xi from the flat branch decreases monotonically towards r_s and
is below 2 % at t = 0.01, while |xi| falls by more than a factor 1e2 between t = 0.30 and 0.01. Exit 0 on PASS,
1 otherwise. Evidence level of the output: numerical.
"""
import sys
import numpy as np
from scipy.integrate import solve_ivp

m, k = 1.0, -0.5
r_s, kappa = 1.0, 1.0
mu_s = -k / m
r_in, w_in = 0.5, 0.12
EPS = 1e-3


def gauss(r, r0, w):
    return np.exp(-((r - r0) / w) ** 2)


def twist(r, P):
    G = gauss(r, r_in, w_in)
    mu = mu_s - kappa * (r_s - r) ** 3 + P * r**2 * G
    dmu = 3 * kappa * (r_s - r) ** 2 + P * (2 * r * G - r**2 * 2 * (r - r_in) / w_in**2 * G)
    return mu, dmu


def profiles(r, h, P):
    mu, dmu = twist(r, P)
    dh = -2 * h * (2 * r * mu**2 + r**2 * mu * dmu) / (1 + r**2 * mu**2)
    Bz = np.sqrt(2 * h)
    dBz = dh / Bz
    F = Bz * (m * mu + k)
    dF = dBz * (m * mu + k) + Bz * m * dmu
    K = k**2 * r**2 + m**2
    f = r**3 * F**2 / K
    df = (3 * r**2 * F**2 + 2 * r**3 * F * dF) / K - r**3 * F**2 * 2 * k**2 * r / K**2
    g = (K - 1) / K * r * F**2 + 2 * k**2 * r**3 / K**2 * Bz * (k - m * mu) * F
    return dh, f, df, g, Bz


def rhs(r, y, P, r_ref):
    h, xi, dxi, S = y
    dh, f, df, g, _ = profiles(r, h, P)
    ddxi = (g * xi - df * dxi) / f
    dS = np.sqrt(max(g, 0.0) / f) if r >= r_ref else 0.0
    return [dh, dxi, ddxi, dS]


def shoot(P, r_end, r_ref=0.7, dense=False):
    return solve_ivp(rhs, (EPS, r_end), [0.5, 1.0, 0.0, 0.0], args=(P, r_ref), method="DOP853",
                     rtol=1e-11, atol=1e-14, dense_output=dense, max_step=2e-3)


def valid(P):
    rr = np.linspace(EPS, r_s - 1e-3, 4000)
    mu, _ = twist(rr, P)
    return bool(np.all(m * mu + k < 0))


def end_sign(P, r_end=0.985):
    if not valid(P):
        return 0.0
    sol = shoot(P, r_end)
    if not sol.success or not np.all(np.isfinite(sol.y[:, -1])) or np.min(sol.y[0]) <= 0:
        return 0.0
    return float(np.sign(sol.y[1, -1]))


print(f"force-free base, mode (m, k) = ({m:g}, {k:g}), r_s = {r_s}, "
      f"mu = {mu_s:g} - {kappa:g} (r_s - r)^3 + P r^2 G(r; {r_in}, {w_in})")
Ps = np.linspace(-20.0, -10.0, 21)
signs = [end_sign(P) for P in Ps]
print("scan P       :", " ".join(f"{P:+.1f}" for P in Ps))
print("sign xi(end) :", " ".join(f"{'+' if s > 0 else '-' if s < 0 else 'x':>{len(f'{P:+.1f}')}}" for s, P in zip(signs, Ps)))
print("               (x: another resonance inside, Bz^2 <= 0, or integration failure)")
bracket = None
for i in range(len(Ps) - 1):
    if signs[i] * signs[i + 1] < 0:
        bracket = (Ps[i], Ps[i + 1], signs[i])
if bracket is None:
    print("VERDICT: FAIL (no marginal value in the scanned family; not evidence against existence elsewhere)")
    sys.exit(1)
lo, hi, s_lo = bracket  # the sign change closest to P = 0
for _ in range(60):
    mid = 0.5 * (lo + hi)
    if end_sign(mid, r_end=0.995) == s_lo:
        lo = mid
    else:
        hi = mid
Pstar = 0.5 * (lo + hi)
print(f"marginal amplitude P* = {Pstar:.12f} (bracket width {hi - lo:.1e})")

sol = shoot(Pstar, 0.992, dense=True)
rr = np.linspace(EPS, 0.96, 4000)
xx = sol.sol(rr)[1]
mus, _ = twist(rr, Pstar)
print("zeros of the marginal xi in (0, r_s - 0.04):", int(np.sum(xx[:-1] * xx[1:] < 0)),
      f"| min Bz^2 = {2 * np.min(sol.sol(rr)[0]):.4f} | range of mu on (0, r_s): [{mus.min():.3f}, {mus.max():.3f}]")


def fg_at(r):
    h = sol.sol(r)[0]
    _, f, _, g, _ = profiles(r, h, Pstar)
    return f, g


ts = np.array([0.30, 0.25, 0.20, 0.16, 0.13, 0.10, 0.08, 0.065, 0.05, 0.04, 0.03, 0.02, 0.015, 0.01])
rows = []
for t in ts:
    r = r_s - t
    h, xi, dxi, S = sol.sol(r)
    f, g = fg_at(r)
    d = 1e-5
    (f1, g1), (f2, g2) = fg_at(r - d), fg_at(r + d)
    if g > 0 and g1 > 0 and g2 > 0:
        lg = -np.sqrt(g / f) - (np.log(f2 * g2) - np.log(f1 * g1)) / (2 * d) / 4
        ratio = xi * (f * g) ** 0.25 * np.exp(S)
    else:
        lg, ratio = float("nan"), float("nan")
    rows.append((t, xi, S, ratio, dxi / xi, lg))
print("  r_s - r      xi           S         xi (fg)^(1/4) e^S    xi'/xi        LG flat branch   rel. dev.")
for t, xi, S, ratio, ld, lg in rows:
    print(f"  {t:7.3f}  {xi:+.5e}  {S:8.4f}  {ratio:+.6e}     {ld:+11.4f}   {lg:+11.4f}     {ld / lg - 1:+.4f}")
sel = [row for row in rows if 0.0099 <= row[0] <= 0.0801]
devs = np.array([abs(row[4] / row[5] - 1) for row in sel])
drop = abs(rows[0][1]) / abs(rows[-1][1])
monotone = bool(np.all(np.isfinite(devs)) and np.all(np.diff(devs) < 0))
print(f"flat-branch test on 0.01 <= t <= 0.08: deviations {' '.join(f'{100 * d:.2f}%' for d in devs)}; "
      f"monotone decreasing: {monotone}; |xi| falls by {drop:.3e} from t = 0.30 to 0.01")
ok = bool(monotone and devs[-1] < 0.02 and drop > 1e2)
print("VERDICT:", "PASS (force-free base: marginal solution regular at the axis follows the flat branch at r_s)"
      if ok else "FAIL")
sys.exit(0 if ok else 1)
