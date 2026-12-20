"""Referee: M45's regular 5-dim form of the one-torus system (S1) = M281's J^1, at M281's tori.
M281's Solov'ev psi_M = R^2 Z^2/E^2 + (R^2-1)^2/4, F = F0  <->  M45's psi_S = (R^2-1)^2 + c R^2 z^2 with c = 4/E^2,
torus s = 4 psi0, and toroidal field ratio: B direction of (psi_M, F0) = B direction of (psi_S/(4 F0), Ipol = 1).
Uses M45's state_matrix (independent derivation through M28's normal form) with psi' = psi_S/(4 F0); d tau/dt scales
by 1/(4 F0).  Prints the singular values of M_k - 1 and the Floquet multipliers.
usage: m45_mono.py k psi0[,psi0,...] E F0"""
import sys
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
sys.path.insert(0, 'swarm/M45')
from regular import state_matrix, curve_point          # noqa: E402
from onetorus import R, z                               # noqa: E402

kv = int(sys.argv[1]); PSI = [float(x) for x in sys.argv[2].split(',')]; E = sp.nsimplify(sys.argv[3]); F0 = sp.nsimplify(sys.argv[4])
c = 4 / E**2
lam = 1 / (4 * F0)
psi = ((R**2 - 1)**2 + c * R**2 * z**2) * lam
cf, lf = float(c), float(lam)

for psi0 in PSI:
    s = 4 * psi0

    def rhs(tau, y):
        Rv, zv, td = curve_point(s, cf, tau)
        A, _, _, _ = state_matrix(psi, Rv, zv, kv)
        return ((A / (td * lf)) @ y.reshape(5, 5)).reshape(-1)

    sol = solve_ivp(rhs, (0.0, 2 * np.pi), np.eye(5, dtype=complex).reshape(-1), method='DOP853', rtol=1e-12, atol=1e-13)
    Mk = sol.y[:, -1].reshape(5, 5)
    ev = np.linalg.eigvals(Mk)
    sv = np.linalg.svd(Mk - np.eye(5), compute_uv=False)
    dm = np.linalg.det(Mk)
    uni = sorted(np.angle(e) / 2 / np.pi for e in ev if abs(abs(e) - 1) < 1e-3)
    print(f"k={kv} psi0={psi0} E={E} F0={F0} (c={cf:.5f}, s={s:.4f}): |det M|={abs(dm):.4e} (1 if resolved)")
    print("  |multipliers|:", " ".join(f"{abs(e):.4e}" for e in ev), "| unimodular arg/2pi:", " ".join(f"{u:+.4f}" for u in uni))
    print("  singular values of M_k - 1:", " ".join(f"{x:.4e}" for x in sv), flush=True)
