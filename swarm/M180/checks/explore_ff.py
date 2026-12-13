"""M180 exploration (numerical): force-free cylindrical bases with a triple-zero resonance of the mode (1, k) at
r_s = 1, mu = mu_s - kappa (1 - r)^3 + P r^2 G(r; r_in, w_in), mu_s = -k. For each parameter set the script
integrates the axis-regular solution of Newcomb's equation to r = 0.975 and prints the number of its zeros and
the sign at the end. A marginal (flat) solution needs a change of the end sign along a family; a family with
zero count 0 throughout is Newcomb-stable on (0, r_s) and has none. Exploration only: no verdict.
"""
import numpy as np
from scipy.integrate import solve_ivp

m = 1.0
r_s = 1.0
EPS = 1e-3


def run(k, kappa, r_in, w_in, P):
    mu_s = -k / m

    def twist(r):
        G = np.exp(-((r - r_in) / w_in) ** 2)
        mu = mu_s - kappa * (r_s - r) ** 3 + P * r**2 * G
        dmu = 3 * kappa * (r_s - r) ** 2 + P * (2 * r * G - r**2 * 2 * (r - r_in) / w_in**2 * G)
        return mu, dmu

    rr = np.linspace(EPS, r_s - 1e-3, 3000)
    if not np.all(k * (m * twist(rr)[0] + k) > 0):
        return None

    def rhs(r, y):
        h, xi, dxi = y
        mu, dmu = twist(r)
        dh = -2 * h * (2 * r * mu**2 + r**2 * mu * dmu) / (1 + r**2 * mu**2)
        Bz = np.sqrt(2 * h)
        F = Bz * (m * mu + k)
        dF = dh / Bz * (m * mu + k) + Bz * m * dmu
        K = k**2 * r**2 + m**2
        f = r**3 * F**2 / K
        df = (3 * r**2 * F**2 + 2 * r**3 * F * dF) / K - r**3 * F**2 * 2 * k**2 * r / K**2
        g = (K - 1) / K * r * F**2 + 2 * k**2 * r**3 / K**2 * Bz * (k - m * mu) * F
        return [dh, dxi, (g * xi - df * dxi) / f]

    sol = solve_ivp(rhs, (EPS, 0.975), [0.5, 1.0, 0.0], method="DOP853", rtol=1e-9, atol=1e-12,
                    max_step=5e-3, dense_output=True)
    if not sol.success or np.min(sol.y[0]) <= 0:
        return None
    x = sol.sol(np.linspace(EPS, 0.975, 3000))[1]
    return int(np.sum(x[:-1] * x[1:] < 0)), ("+" if x[-1] > 0 else "-")


Ps = [0.0, -2.0, -5.0, -10.0, -20.0, -40.0, -80.0, -160.0]
print("entries: zeros/end sign of the axis-regular solution; x = another resonance inside or invalid base")
print("columns P =", " ".join(f"{P:7.0f}" for P in Ps))
for k in (-0.2, -0.5, -1.0, -2.0, -4.0):
    for kappa in (1.0, 0.2):
        for r_in, w_in in ((0.5, 0.12), (0.5, 0.3), (0.75, 0.1)):
            out = []
            for P in Ps:
                res = run(k, kappa, r_in, w_in, P)
                out.append("      x" if res is None else f"{res[0]:6d}{res[1]}")
            print(f"k={k:5.1f} kappa={kappa:3.1f} bump=({r_in},{w_in}):", " ".join(out))
