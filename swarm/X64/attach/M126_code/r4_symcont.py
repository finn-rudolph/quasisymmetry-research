"""
Continuation test on the stellarator-symmetric slice: does the extra first-order deformation of a symmetric Killing
jet (exact kernel computation, code/sym_extra.py) extend to genuine non-Killing solutions of levels <= 4 ?
Square system in y = (k, gamma, beta, rho; hF, hFF, omF, lFF, lGG):  Phi_2 = ... = Phi_16 = 0,  m = eps,
solved by Newton from the Killing jet y_K + (kernel direction).  Then Phi_18, Phi_20, Phi_22 are evaluated:
for a genuine family they vanish; for an obstructed deformation they are O(eps^2).
usage: python3 code/r4_symcont.py eps [r]
"""
import sys, time
import numpy as np
from r4_test import load
import r4_sym
from r4_sym import Sys, mfun

eps = float(sys.argv[1]); r = float(sys.argv[2]) if len(sys.argv) > 2 else 1.5
polys = load()
yK = np.array([1.0, 7 / 5, 1 / 5, -2 / 5, -21 / 25, -6881 / 1250, 3 / 10, -43101 / 2500, 1 / 2], dtype=complex)
# a kernel vector of the linearised symmetric system (from sym_extra.py: the one with d hF = 1)
v = np.zeros(9, dtype=complex)
v[0] = 5606458988275 / 12280431209018; v[1] = 80308343325 / 250621045082
v[2] = 705284849655 / 12280431209018; v[3] = 970715949493 / 12280431209018; v[4] = 1.0
r4_sym.M = 8; r4_sym.NTOP = 22
S = Sys(polys, eps, r=r)
h = 1e-6
dm = (mfun((yK + h * v)[None, :])[0] - mfun((yK - h * v)[None, :])[0]).real / (2 * h)
t0 = time.time()
F0, hi0, _ = S.F(yK[None, :], full=True)
print("at the Killing jet: |Phi_2..16| max %.1e, |Phi_18,20,22| = %s, m = %.1e; dm(v) = %.4f" % (
    np.abs(F0[0][:8]).max(), np.abs(hi0[0]), abs(mfun(yK[None, :])[0]), dm), flush=True)
y = yK + (eps / dm) * v
Fl, hil, _ = S.F(y[None, :], full=True)
print("eps=%.3g: linear predictor: scaled |Phi_2..16| max %.2e (expected O(eps^2)), |Phi_18,20,22| = %s" % (
    eps, np.abs(Fl[0][:8]).max(), np.array2string(np.abs(hil[0]), precision=2)), flush=True)
ys, nf, it = S.solve(y, maxit=40, tol=1e-11, real=True)
Fs, his, _ = S.F(ys[None, :], full=True)
print("eps=%.3g: Newton on {Phi_2..16 = 0, m = eps}: |F| = %.1e after %d its; m = %.4g; y - yK = %s" % (
    eps, nf, it, mfun(ys[None, :])[0].real, np.array2string((ys - yK).real, precision=4, max_line_width=200)), flush=True)
print("eps=%.3g: at that point scaled |Phi_18|, |Phi_20|, |Phi_22| = %s   [%.0fs]" % (
    eps, np.array2string(np.abs(his[0]), precision=3), time.time() - t0), flush=True)
