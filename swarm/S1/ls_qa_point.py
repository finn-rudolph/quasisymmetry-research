"""S1 first test: where does a published near-axis QS design sit in (AX)'s parameter space (h0, g0, s0)?

Design: Landreman & Sengupta 2019 (refs/near_axis_quasisymmetry.tex l. 600-612), vacuum QA, 2 field periods,
  R0 = 1 + 0.155 cos 2phi + 0.0102 cos 4phi,  z0 = 0.154 sin 2phi + 0.0111 sin 4phi,  etabar = 0.640, I2 = 0,
  sigma(0) = 0 (stellarator-symmetric); the paper reports iota0 = 0.420.
First-order theory (LS19 eq. sigma_quasisymmetry, l. 253, vacuum):
  dsigma/dphi_B + (iota0 - N)(etabar^4/kappa^4 + 1 + sigma^2) + 2 (G0/B0)(etabar^2/kappa^2) s_psi tau = 0,
  dl/dphi_B = G0/B0 = L/(2 pi), sigma periodic.
Dictionary (swarm/S1/dictionary_check.py, exact): in units of the curvature kappa at the crossing,
  A = etabar^2/kappa^2, mu = (iota0 - N)/(G0/B0)/kappa, tau_ours = -s_psi tau_LS / kappa,
  g0 = 2 mu A, h0 = mu A - tau_ours, s0 = h0 + (mu/2)(1/A - A),  and sigma'_l / kappa = -2 A s0.
Numerical (float64, scipy); the dictionary itself is exact.
Run: .venv/bin/python swarm/S1/ls_qa_point.py
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

nfp = 2
etabar = 0.640
N = 0  # QA: the normal vector does not rotate poloidally (helicity 0)

def axis(phi):
    R = 1 + 0.155 * np.cos(2 * phi) + 0.0102 * np.cos(4 * phi)
    Rp = -0.31 * np.sin(2 * phi) - 0.0408 * np.sin(4 * phi)
    Rpp = -0.62 * np.cos(2 * phi) - 0.1632 * np.cos(4 * phi)
    Rppp = 1.24 * np.sin(2 * phi) + 0.6528 * np.sin(4 * phi)
    z = 0.154 * np.sin(2 * phi) + 0.0111 * np.sin(4 * phi)
    zp = 0.308 * np.cos(2 * phi) + 0.0444 * np.cos(4 * phi)
    zpp = -0.616 * np.sin(2 * phi) - 0.1776 * np.sin(4 * phi)
    zppp = -1.232 * np.cos(2 * phi) - 0.7104 * np.cos(4 * phi)
    c, s = np.cos(phi), np.sin(phi)
    # r = (R c, R s, z); derivatives in phi
    r1 = np.array([Rp * c - R * s, Rp * s + R * c, zp])
    r2 = np.array([Rpp * c - 2 * Rp * s - R * c, Rpp * s + 2 * Rp * c - R * s, zpp])
    r3 = np.array([Rppp * c - 3 * Rpp * s - 3 * Rp * c + R * s,
                   Rppp * s + 3 * Rpp * c - 3 * Rp * s - R * c, zppp])
    cr = np.cross(r1, r2)
    lp = np.linalg.norm(r1)
    kappa = np.linalg.norm(cr) / lp**3
    tau = np.dot(cr, r3) / np.dot(cr, cr)
    return lp, kappa, tau

# arclength
ph = np.linspace(0, 2 * np.pi, 20001)
lps = np.array([axis(p)[0] for p in ph])
L = np.trapezoid(lps, ph) if hasattr(np, 'trapezoid') else np.trapz(lps, ph)
Gb = L / (2 * np.pi)
# map Boozer phi_B (proportional to arclength) to cylindrical phi
cum = np.concatenate([[0], np.cumsum(0.5 * (lps[1:] + lps[:-1]) * np.diff(ph))])
def phi_of_phiB(pB):
    return np.interp((pB % (2 * np.pi)) * Gb, cum, ph)

def rhs(pB, y, iota, spsi):
    lp, kap, tau = axis(phi_of_phiB(pB))
    sig = y[0]
    return [-(iota - N) * (etabar**4 / kap**4 + 1 + sig**2) - 2 * Gb * (etabar**2 / kap**2) * spsi * tau]

def mismatch(iota, spsi):
    sol = solve_ivp(rhs, [0, 2 * np.pi / nfp], [0.0], args=(iota, spsi), rtol=1e-10, atol=1e-12)
    return sol.y[0, -1]

for spsi in (+1, -1):
    try:
        iota = brentq(mismatch, -3, 3, args=(spsi,), xtol=1e-12)
    except ValueError:
        print('s_psi = %+d: no sign change of the period map on [-3, 3]' % spsi)
        continue
    print('s_psi = %+d: iota0 = %.4f  (L = %.5f, G0/B0 = %.5f)' % (spsi, iota, L, Gb))
    for pB0, name in ((0.0, 'phi = 0'), (np.pi / nfp, 'phi = pi/nfp')):
        phi0 = phi_of_phiB(pB0)
        lp, kap, tau_LS = axis(phi0)
        sigp_B = rhs(pB0, [0.0], iota, spsi)[0]          # d sigma / d phi_B at sigma = 0
        sigp_l = sigp_B / Gb                               # per unit arclength
        A = etabar**2 / kap**2
        mu = (iota - N) / Gb / kap
        tau_o = -spsi * tau_LS / kap
        g0 = 2 * mu * A
        h0 = mu * A - tau_o
        s0 = h0 + 0.5 * mu * (1 / A - A)
        v = g0 - 4 * h0 + 4 * s0
        print('  %-13s kappa = %.4f, tau_LS = %+.4f, A = %.4f, mu = %+.4f (kappa units)' % (name, kap, tau_LS, A, mu))
        print('    (h0, g0, s0) = (%+.4f, %+.4f, %+.4f);  v = %+.4f, g0 v = %.4f = 4 mu^2 = %.4f;'
              ' sigma\'_l/kappa = %+.4f vs -2 A s0 = %+.4f; s0/|h0| = %+.3f, g0/h0 = %+.3f'
              % (h0, g0, s0, v, g0 * v, 4 * mu**2, sigp_l / kap, -2 * A * s0, s0 / abs(h0), g0 / h0))
