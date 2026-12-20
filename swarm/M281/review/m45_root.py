"""Referee: locate an exceptional torus (a Floquet multiplier of M45's 5-dim one-torus system, mode k, equal to 1;
there J^1 = M45's (S1) has a non-Killing kernel) of M281's Solov'ev (E, F0) by bisection in psi0 on the sign of
f = prod_j sin(theta_j / 2) over the unimodular multipliers e^{i theta_j}, theta_j in (-pi, pi]; f changes sign
exactly when one theta_j crosses 0 (M45 Lemma 3: multipliers come in pairs lambda, 1/conj(lambda)).
usage: m45_root.py k a b E F0 [nsteps]""" 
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


def f(psi0):
    Mk = mono(psi0)
    ev = np.linalg.eigvals(Mk)
    uni = [e for e in ev if abs(abs(e) - 1) < 1e-3]
    th = sorted(np.angle(e) for e in uni)
    sv = np.linalg.svd(Mk - np.eye(5), compute_uv=False)
    val = float(np.prod([np.sin(t / 2) for t in th]))
    print(f"psi0={psi0:.10f} n_unimodular={len(uni)} theta/2pi = " + " ".join(f"{t/2/np.pi:+.6f}" for t in th)
          + f" | f = {val:+.4e} | smin(M-1) = {sv[-1]:.3e} {sv[-2]:.3e} | |det M| = {abs(np.linalg.det(Mk)):.3e}", flush=True)
    assert len(uni) == 3
    return val


fa, fb = f(a), f(b)
assert fa * fb < 0
for _ in range(nsteps):
    m = 0.5 * (a + b)
    fm = f(m)
    if fm * fa < 0:
        b = m
    else:
        a, fa = m, fm
print(f"exceptional torus (k={kv}) in [{a:.10f}, {b:.10f}]")
