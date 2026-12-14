"""Flat weak-field model, single-harmonic profile: formal solutions of the second-order closure condition at a zero.

Model (proof.md, section 8).  Phi = z + eta Re(phi(x,y) e^{ikz}) + O(eta^2), (Delta - k^2) phi = 0.  Closure to second
order holds iff J[phi] = |phi_w|^2 - |phi_wbar|^2 is harmonic.  A transverse candidate with a single-harmonic profile
needs a zero of phi with J != 0 there.  With k = 2, w = x + iy:  phi = sum a_{p-q} w^p wbar^q / (p! q!), and
Delta J = 0 is  E := N_2 + 2 N_1 - N_{-2} - 2 N_{-1} = 0,  N_n = |d^n phi|^2 (d = d/dw for n>0, d/dwbar for n<0).

Unknowns: a_m, |m| <= D.  Gauge: a_0 = 0 (zero at the origin), a_1 = 1, a_{-1} = t >= 0 real; J(0) = 1 - t^2.
Equations: d^p dbar^q E (0) = 0 for p + q <= D - 2; they involve exactly a_m with |m| <= D.
Float64 least squares from random starts.  Usage: flat2.py D t nstart [seed]
"""
import sys
import numpy as np
from math import comb
from scipy.optimize import least_squares


def build(D):
    dE = D - 2
    eqs, E, M1, M2, W = [], [], [], [], []
    for p in range(dE + 1):
        for q in range(0, min(p, dE - p) + 1):
            e = len(eqs)
            eqs.append((p, q))
            for n, wt in ((2, 1.0), (1, 2.0), (-2, -1.0), (-1, -2.0)):
                for i in range(p + 1):
                    for j in range(q + 1):
                        E.append(e)
                        M1.append(n + i - j + D)
                        M2.append(n + (q - j) - (p - i) + D)
                        W.append(wt * comb(p, i) * comb(q, j))
    return eqs, np.array(E), np.array(M1), np.array(M2), np.array(W)


class Sys:
    def __init__(self, D):
        self.D = D
        self.eqs, self.E, self.M1, self.M2, self.W = build(D)
        self.ne = len(self.eqs)
        self.diag = np.array([p == q for p, q in self.eqs])
        # scale of each equation: sum of |weights| (so that residuals are comparable)
        self.sc = np.bincount(self.E, weights=np.abs(self.W), minlength=self.ne)

    def E_of(self, a):
        t = self.W * a[self.M1] * np.conj(a[self.M2])
        return np.bincount(self.E, weights=t.real, minlength=self.ne) + 1j * np.bincount(self.E, weights=t.imag,
                                                                                           minlength=self.ne)

    def pack(self, x, t):
        D = self.D
        a = np.zeros(2 * D + 1, dtype=complex)
        a[D + 1] = 1.0
        a[D - 1] = t
        z = x[0::2] + 1j * x[1::2]
        a[D + 2:] = z[:D - 1]
        a[:D - 1] = z[D - 1:][::-1]  # a_{-2}, a_{-3}, ... stored reversed
        return a

    def res(self, x, t):
        e = self.E_of(self.pack(x, t)) / self.sc
        return np.concatenate([e.real, e.imag[~self.diag]])


if __name__ == '__main__':
    D = int(sys.argv[1])
    t = float(sys.argv[2])
    ns = int(sys.argv[3])
    seed = int(sys.argv[4]) if len(sys.argv) > 4 else 0
    S = Sys(D)
    # sanity: the exact solution phi = A e^{2x} + i y e^{-2x}, a_m = A + (-1)^(m-1) m/2, has E = 0
    A = 0.3 + 0.7j
    m = np.arange(-D, D + 1)
    ak = A + (-1.0) ** (m - 1) * m / 2
    print(f"== D={D}, t={t}: {S.ne} equations ({S.ne + int((~S.diag).sum())} real), {4 * (D - 1)} real unknowns")
    print(f"   sanity, exact solution A e^(2x) + i y e^(-2x): max |E_pq|/scale = {np.abs(S.E_of(ak) / S.sc).max():.2e}")
    # sanity 2: a totally real solution c*rho has E = 0 (and J = 0): a_{-m} = e^{ig} conj(a_m)
    rng = np.random.default_rng(seed)
    b = rng.normal(size=D + 1) + 1j * rng.normal(size=D + 1)
    ar = np.concatenate([np.exp(0.4j) * np.conj(b[1:][::-1]), [np.exp(0.2j) * abs(b[0])], b[1:]])
    print(f"   sanity, totally real solution: max |E_pq|/scale = {np.abs(S.E_of(ar) / S.sc).max():.2e}")
    out = []
    for s in range(ns):
        x0 = rng.normal(size=4 * (D - 1)) * rng.choice([0.3, 1.0, 3.0])
        try:
            r = least_squares(S.res, x0, args=(t,), method='trf', x_scale='jac', xtol=1e-15, ftol=1e-15, gtol=1e-15,
                              max_nfev=400)
        except Exception as ex:
            print("   start", s, "failed:", ex)
            continue
        out.append((np.abs(r.fun).max(), r.x))
    out.sort(key=lambda o: o[0])
    print("   max |residual| after least squares, sorted over starts:")
    print("   " + " ".join(f"{o[0]:.1e}" for o in out))
    best = out[0]
    a = S.pack(best[1], t)
    print(f"   best: max |residual| = {best[0]:.3e}; its coefficients a_m (m = -D..D):")
    for mm, am in zip(m, a):
        print(f"     a[{mm:+d}] = {am.real:+.10f} {am.imag:+.10f}i   |a| = {abs(am):.6f}")
    dn = [abs(a[D + n]) ** 2 - abs(a[D - n]) ** 2 for n in range(1, D + 1)]
    print("   hierarchy check |a_n|^2 - |a_-n|^2 over (-1)^(n+1) n (1 - t^2): " +
          " ".join(f"{dn[n - 1] / ((-1) ** (n + 1) * n * (1 - t * t)):.6f}" if abs(1 - t * t) > 0 else "-"
                   for n in range(1, D + 1)))
