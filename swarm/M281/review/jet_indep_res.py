"""Referee: J^1, J^2 at the resonant torus iota = p/q of a Solov'ev background, with the referee's own iota
(q = (1/2pi) oint B_phi/(R B_pol) dl on the level curve, geometric angle about RC) and jet_indep.build.
usage: jet_indep_res.py n M p q E F0 lo hi"""
import sys
import numpy as np
import scipy.linalg as sla
from scipy.optimize import brentq
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from jet_indep import build

def iota(psi0, E, F0, RC=1.05, N=4096):
    th = 2 * np.pi * np.arange(N) / N
    c, s = np.cos(th), np.sin(th)
    psi = lambda R, Z: R**2 * Z**2 / E**2 + (R**2 - 1)**2 / 4
    gR = lambda R, Z: 2 * R * Z**2 / E**2 + R * (R**2 - 1)
    gZ = lambda R, Z: 2 * R**2 * Z / E**2
    rho = np.sqrt(psi0) * np.ones(N)
    for _ in range(100):
        R, Z = RC + rho * c, rho * s
        d = (psi(R, Z) - psi0) / (gR(R, Z) * c + gZ(R, Z) * s)
        rho -= d
        if np.max(abs(d)) < 1e-15:
            break
    R, Z = RC + rho * c, rho * s
    ks = np.fft.fftfreq(N, 1.0 / N)
    rth = np.real(np.fft.ifft(1j * ks * np.fft.fft(rho)))
    dl = np.hypot(rth * c - rho * s, rth * s + rho * c)
    Bp = np.hypot(gR(R, Z), gZ(R, Z)) / R
    q = np.mean((F0 / R) / (R * Bp) * dl)
    return 1 / q

if __name__ == '__main__':
    n, M, p, q = (int(v) for v in sys.argv[1:5])
    E, F0, lo, hi = (float(v) for v in sys.argv[5:9])
    psi0 = brentq(lambda x: iota(x, E, F0) - p / q, lo, hi, xtol=1e-15)
    print(f"resonant torus psi0={psi0:.12f} iota={iota(psi0, E, F0):.12f}; iota(0.03)={iota(0.03, E, F0):.6f}", flush=True)
    for j in (1, 2):
        A, chk, geo = build('sol', (E, F0), n, M, j, psi0)
        sv = sla.svdvals(A)[::-1]
        print(f"  n={n} M={M} jet{j}: smallest " + " ".join("%.3e" % v for v in sv[:4]) + f" | max {sv[-1]:.2e}", flush=True)
