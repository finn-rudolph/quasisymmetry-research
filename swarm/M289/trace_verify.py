"""Second evaluation of a saved trace (out/trace_*.npz from trace.py), by a different route.

trace.py differentiates x(theta,phi) = X(theta + A, phi + C) by the chain rule with analytic derivatives of the
surface map X. Here only positions are used: x is evaluated on a grid and differentiated by FFT. Then
  E1 = v.Y/r0^2,  E2 = (|v|^2 - phi-mean)/r0^2,  v = x_phi + iota x_theta,  Y = x_theta - kappa x_phi,
and the conditions for a trace in the sense of kam.md are tested directly:
  beta = X^flat with X = v/sqrt(g), sqrt(g) = |v|^2/(1 + iota kappa):  beta_theta = kappa, beta_phi = 1 (G = 1);
  |X| = (1 + iota kappa)/|v| independent of phi;
  distance of the points from the surface r = r0(1 + eps cos(mf t - nf p)) (recomputed from Cartesian x).

Usage: swarm/sw run M289 swarm/M289/trace_verify.py swarm/M289/out/<file>.npz
"""
import sys
import numpy as np

z = np.load(sys.argv[1])
u, mA, mC = z['u'], z['mA'], z['mC']
eps, iota, R0, r0, mf, nf = (float(z[k]) for k in ('eps', 'iota', 'R0', 'r0', 'mf', 'nf'))
nA, nC = len(mA), len(mC)
a, c, kappa = u[:2 * nA], u[2 * nA:2 * nA + 2 * nC], u[-1]
M, Nn = int(mC[:, 0].max()), int(np.abs(mC[:, 1]).max())
Nt, Np = 6 * M, 8 * Nn + 8
th = 2 * np.pi * np.arange(Nt) / Nt
ph = 2 * np.pi * np.arange(Np) / Np
TH, PH = np.meshgrid(th, ph, indexing='ij')


def synth(modes, coef):
    out = np.zeros_like(TH)
    n = len(modes)
    for k, (m, nn) in enumerate(modes):
        arg = m * TH + nn * PH
        out += coef[k] * np.cos(arg) + coef[n + k] * np.sin(arg)
    return out


A, C = synth(mA, a), synth(mC, c)
t, p = TH + A, PH + C
r = r0 * (1 + eps * np.cos(mf * t - nf * p))
rho = R0 + r * np.cos(t)
x = np.stack([rho * np.cos(p), rho * np.sin(p), r * np.sin(t)])

kt = np.fft.fftfreq(Nt, 1.0 / Nt)[:, None]
kp = np.fft.fftfreq(Np, 1.0 / Np)[None, :]
F = np.fft.fft2(x, axes=(1, 2))
xt = np.real(np.fft.ifft2(1j * kt * F, axes=(1, 2)))
xp = np.real(np.fft.ifft2(1j * kp * F, axes=(1, 2)))
v = xp + iota * xt
Y = xt - kappa * xp
v2 = np.sum(v * v, axis=0)
E1 = np.sum(v * Y, axis=0) / r0**2
E2 = (v2 - v2.mean(axis=1, keepdims=True)) / r0**2
GI = 1 + iota * kappa
sqrtg = v2 / GI
bt = np.sum(v * xt, axis=0) / sqrtg
bp = np.sum(v * xp, axis=0) / sqrtg
Bm = GI / np.sqrt(v2)
# the points lie on the surface: recover (t, p, r) from Cartesian coordinates
p2 = np.arctan2(x[1], x[0])
rho2 = np.hypot(x[0], x[1])
t2 = np.arctan2(x[2], rho2 - R0)
r2 = np.hypot(rho2 - R0, x[2])
onsurf = np.abs(r2 - r0 * (1 + eps * np.cos(mf * t2 - nf * p2))).max()
# non-axisymmetry of the surface in the Boozer parametrisation: phi-variation of the distance to the axis circle
nonax = np.abs(r2 - r2.mean(axis=1, keepdims=True)).max()
print("file %s: eps = %g, M = %d, Nn = %d, grid %dx%d" % (sys.argv[1], eps, M, Nn, Nt, Np))
print("max|E1| = %.2e, max|E2| = %.2e (FFT derivatives of positions)" % (np.abs(E1).max(), np.abs(E2).max()))
print("beta_theta - kappa: %.2e, beta_phi - 1: %.2e" % (np.abs(bt - kappa).max(), np.abs(bp - 1).max()))
print("|B| in [%.6f, %.6f], phi-variation at fixed theta %.2e" %
      (Bm.min(), Bm.max(), np.abs(Bm - Bm.mean(axis=1, keepdims=True)).max()))
print("points on the surface to %.1e; phi-variation of the minor radius along Boozer phi %.3e (r0 eps = %.3e)" %
      (onsurf, nonax, r0 * eps))
ok = max(np.abs(E1).max(), np.abs(E2).max()) < 1e-7 and onsurf < 1e-13
print("PASS" if ok else "FAIL")
sys.exit(0 if ok else 3)
