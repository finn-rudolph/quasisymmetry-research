"""Exploration: flat weak-field model with two harmonics (open case of Proposition 9; proof.md section 8, remark 4).

Unknowns: phi1 = sum a_m I_m(r) e^{im th}, phi2 = sum b_m I_m(2r) e^{im th} (k = 1 and 2), a closed curve
Gamma: r(th) = r0 + sum_{l<=LG} (p_l cos l th + q_l sin l th) around the zero of phi1 at the origin, and a phase
beta(th) = th + beta0 + sum_{l<=LG} (u_l cos l th + v_l sin l th) (winding M = 1 enforced).
Conditions:
  closure   Delta ( J[phi1] + J[phi2]/2 ) = 0                          at collocation points inside Gamma
            (r = rho r(th), rho = 1/6 .. 1, 24 angles),
  boundary  phi1 = e^{i beta},  phi2 = c2 e^{2 i beta}  on Gamma       at NB points
            (first-order strength with two harmonics on a transverse torus).
Gauge: a_0 = 0, a_1 real, a_{-1} real, c2 real and fixed.
Control: one harmonic (c2 = 0, phi2 = 0). Proposition 9 says there is no solution, so the residual of the control
cannot tend to zero as the truncation D grows. A solution with two harmonics would show as a residual decaying with
D. Float64 least squares, finite-difference Jacobian.  Usage: twoharm.py c2 D seed [scale]

(Version 1 of this script imposed only |phi1| = 1 at 32 separate points. That accepts totally real phi1, whose level
set |phi1| = 1 has two components and no winding. Version 2 imposed closure on the fixed disk r <= 1.2 and let Gamma
escape to r = 7.4 with phi1 tiny in the disk. Neither set of runs is used; see twoharm_v1.txt. My attempts to stop
them had no effect, so both batches ran on; see the notes in twoharm_v1.txt and result.md.)
"""
import sys
import numpy as np
from scipy.special import iv
from scipy.optimize import least_squares

RS = 1.2
NB = 48
LG = 6


def mats(D, k, r, th):
    """Matrices (points x modes) of phi, phi_w, phi_wbar, phi_ww, phi_wbarwbar for the basis
    I_m(k r) e^{i m th} / I_|m|(k RS), m = -D..D."""
    m = np.arange(-D, D + 1)
    nrm = iv(np.abs(m), k * RS)
    out = []
    for s, pw in ((0, 0), (-1, 1), (1, 1), (-2, 2), (2, 2)):
        B = iv((m + s)[None, :], k * r[:, None]) * np.exp(1j * (m + s)[None, :] * th[:, None])
        out.append((k / 2.0) ** pw * B / nrm[None, :])
    return out


class Prob:
    def __init__(self, D, c2):
        self.D, self.c2 = D, c2
        rr = RS * (np.arange(6) + 1) / 6.0
        tt = 2 * np.pi * (np.arange(24) + 0.5) / 24
        R, T = np.meshgrid(rr, tt, indexing='ij')
        self.rho, self.tc = R.ravel() / RS, T.ravel()
        self.tb = 2 * np.pi * np.arange(NB) / NB
        l = np.arange(1, LG + 1)
        self.C = np.cos(l[None, :] * self.tb[:, None])
        self.S = np.sin(l[None, :] * self.tb[:, None])
        self.Cc = np.cos(l[None, :] * self.tc[:, None])
        self.Sc = np.sin(l[None, :] * self.tc[:, None])
        self.a1 = iv(1, RS) / iv(1, 1.0)  # helical phi1 has |phi1| = 1 on r = 1
        self.two = c2 != 0.0
        self.nm = 2 * D + 1
        self.idx = [i for i in range(self.nm) if i not in (D - 1, D, D + 1)]
        self.na = 2 + 2 * len(self.idx)
        self.nb = 2 * self.nm if self.two else 0
        self.ng = 2 * (2 * LG + 1)

    def nx(self):
        return self.na + self.nb + self.ng

    def unpack(self, x):
        D = self.D
        a = np.zeros(self.nm, dtype=complex)
        a[D + 1] = x[0]
        a[D - 1] = x[1]
        z = x[2:self.na]
        a[self.idx] = z[0::2] + 1j * z[1::2]
        p = self.na
        b = np.zeros(self.nm, dtype=complex)
        if self.two:
            z = x[p:p + self.nb]
            b = z[0::2] + 1j * z[1::2]
            p += self.nb
        g = x[p:p + 2 * LG + 1]
        h = x[p + 2 * LG + 1:p + 2 * (2 * LG + 1)]
        r = g[0] + self.C @ g[1:LG + 1] + self.S @ g[LG + 1:]
        beta = self.tb + h[0] + self.C @ h[1:LG + 1] + self.S @ h[LG + 1:]
        rc = self.rho * (g[0] + self.Cc @ g[1:LG + 1] + self.Sc @ g[LG + 1:])
        return a, b, r, beta, rc

    def x0(self, rng, scale):
        x = np.zeros(self.nx())
        x[0] = self.a1
        x[1] = scale * rng.normal()
        x[2:self.na] = scale * rng.normal(size=self.na - 2)
        p = self.na
        if self.two:
            bz = scale * (rng.normal(size=self.nm) + 1j * rng.normal(size=self.nm))
            bz[self.D + 2] += self.c2 * iv(2, 2 * RS) / iv(2, 2.0)  # helical: phi2 = c2 e^{2 i th} on r = 1
            x[p:p + self.nb:2] = bz.real
            x[p + 1:p + self.nb:2] = bz.imag
            p += self.nb
        x[p] = 1.0
        return x

    def res(self, x):
        a, b, r, beta, rc = self.unpack(x)
        f1 = [M @ a for M in mats(self.D, 1.0, rc, self.tc)]
        lap = 2.0 * (abs(f1[1]) ** 2 - abs(f1[2]) ** 2) + 4.0 * (abs(f1[3]) ** 2 - abs(f1[4]) ** 2)
        if self.two:
            f2 = [M @ b for M in mats(self.D, 2.0, rc, self.tc)]
            lap = lap + 0.5 * (8.0 * (abs(f2[1]) ** 2 - abs(f2[2]) ** 2) + 4.0 * (abs(f2[3]) ** 2 - abs(f2[4]) ** 2))
        m = np.arange(-self.D, self.D + 1)
        E = np.exp(1j * m[None, :] * self.tb[:, None])
        d1 = (iv(m[None, :], r[:, None]) * E / iv(np.abs(m), RS)[None, :]) @ a - np.exp(1j * beta)
        out = [lap, d1.real, d1.imag]
        if self.two:
            d2 = (iv(m[None, :], 2 * r[:, None]) * E / iv(np.abs(m), 2 * RS)[None, :]) @ b - self.c2 * np.exp(2j * beta)
            out += [d2.real, d2.imag]
        return np.concatenate(out)


if __name__ == '__main__':
    c2, D, seed = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    scale = float(sys.argv[4]) if len(sys.argv) > 4 else 0.02
    P = Prob(D, c2)
    rng = np.random.default_rng(seed)
    x0 = P.x0(rng, scale)
    r0 = P.res(x0)
    lo = np.full(P.nx(), -np.inf)
    hi = np.full(P.nx(), np.inf)
    lo[0], hi[0] = 0.2 * P.a1, 5.0 * P.a1
    p = P.na + P.nb
    lo[p], hi[p] = 0.8, 1.1  # mean radius of Gamma in units of 1/k: the residual scales with a power of it
    lo[p + 1:p + 2 * LG + 1], hi[p + 1:p + 2 * LG + 1] = -0.25, 0.25
    lo[p + 2 * LG + 1:], hi[p + 2 * LG + 1:] = -0.5, 0.5
    lo[p + 2 * LG + 1], hi[p + 2 * LG + 1] = -np.pi, np.pi
    sol = least_squares(P.res, x0, bounds=(lo, hi), method='trf', x_scale='jac', xtol=1e-14, ftol=1e-14, gtol=1e-14,
                        max_nfev=300)
    a, b, r, beta, _ = P.unpack(sol.x)
    f = sol.fun
    ncl = P.rho.size
    t = abs(a[D - 1]) / abs(a[D + 1])
    db = np.diff(np.concatenate([beta, [beta[0] + 2 * np.pi]]))
    print(f"c2={c2} D={D} seed={seed} scale={scale}: unknowns {P.nx()}, equations {f.size}; start max|res| "
          f"{abs(r0).max():.2e}; end rms {np.sqrt(np.mean(f * f)):.3e}, max closure {abs(f[:ncl]).max():.3e}, "
          f"max boundary {abs(f[ncl:]).max():.3e}; r in [{r.min():.3f},{r.max():.3f}]; min step of beta "
          f"{db.min():.3f} (mean {2 * np.pi / NB:.3f}); |a_-1/a_1| = {t:.4f}; a_1/a_1(helical) = "
          f"{a[D + 1].real / P.a1:.4f}; max|a| {abs(a).max():.2e} max|b| {abs(b).max():.2e}; nfev {sol.nfev} "
          f"status {sol.status}", flush=True)
