"""Referee: locate, by bisection in psi0, the torus of M281's Solov'ev (E, F0) where two unimodular Floquet
multipliers of M45's 5-dim one-torus system (mode k) collide at +1 and leave the unit circle as a real pair
(lambda, 1/lambda), lambda > 1.  At that torus 1 is a multiplier, so J^1 (= M45's (S1)) has a non-Killing kernel.
Classification: 'pair' if the second-largest |multiplier| exceeds 1 + thr (the largest is the strong hyperbolic one).
usage: m45_bisect.py k a b E F0 [nsteps] [thr]   (a: unimodular side, b: real-pair side)"""
import sys
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
sys.path.insert(0, 'swarm/M45')
from regular import state_matrix, curve_point          # noqa: E402
from onetorus import R, z                               # noqa: E402

kv = int(sys.argv[1]); a = float(sys.argv[2]); b = float(sys.argv[3])
E = sp.nsimplify(sys.argv[4]); F0 = sp.nsimplify(sys.argv[5])
nsteps = int(sys.argv[6]) if len(sys.argv) > 6 else 24
thr = float(sys.argv[7]) if len(sys.argv) > 7 else 2e-3
c = 4 / E**2; lam = 1 / (4 * F0)
psi = ((R**2 - 1)**2 + c * R**2 * z**2) * lam
cf, lf = float(c), float(lam)


def mono(psi0):
    s = 4 * psi0
    def rhs(tau, y):
        Rv, zv, td = curve_point(s, cf, tau)
        A, _, _, _ = state_matrix(psi, Rv, zv, kv)
        return ((A / (td * lf)) @ y.reshape(5, 5)).reshape(-1)
    sol = solve_ivp(rhs, (0.0, 2 * np.pi), np.eye(5, dtype=complex).reshape(-1), method='DOP853', rtol=1e-12, atol=1e-13)
    return sol.y[:, -1].reshape(5, 5)


def report(psi0):
    Mk = mono(psi0)
    ev = np.linalg.eigvals(Mk)
    mods = np.sort(np.abs(ev))[::-1]
    sv = np.linalg.svd(Mk - np.eye(5), compute_uv=False)
    near1 = sorted(ev, key=lambda e: abs(e - 1))[:2]
    side = 'pair' if mods[1] > 1 + thr else 'unimodular'
    print(f"psi0={psi0:.10f} {side:10s} |mult| = " + " ".join(f"{m:.6e}" for m in mods)
          + " | two nearest 1: " + " ".join(f"{e.real:+.6f}{e.imag:+.6f}i" for e in near1)
          + f" | smin(M-1) = {sv[-1]:.3e} {sv[-2]:.3e}", flush=True)
    return side


sa, sb = report(a), report(b)
assert sa == 'unimodular' and sb == 'pair', (sa, sb)
for _ in range(nsteps):
    m = 0.5 * (a + b)
    if report(m) == 'pair':
        b = m
    else:
        a = m
print(f"collision torus in [{a:.10f}, {b:.10f}]")
