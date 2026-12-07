"""Do the periodic linear modes of Proposition 9 (q = 0) continue to helices with q != 0?  (float exploration)

Reversible constants (omG = lFG = 0) and a helix with imaginary q = i qI != 0 (this is the class invariant under the
reversal; for real q the eigenvalues leave the imaginary axis): for fixed qI, solve G(t, omF, lGG) = 0, where
G = (Re lambda, dR0.v, level-5 residual) are the seven real conditions of the linear test of Proposition 8
(work/lincont.py), starting from one of the six quadrupole-free helices and following the eigenvalue i nu.
G = 0 means: the linear test of Proposition 8 fails at this chart helix (for the level-5 constants printed).

    python3 -u work/q0/branch.py K SIGN      (K = 1..6: which helix of Proposition 9;  SIGN = 1 or -1: sign of qI)
"""
import sys; sys.path.insert(0, 'work')
from fractions import Fraction
import numpy as np, linper as LP, lincont as LC
from num import ALL
from scipy.optimize import least_squares
np.set_printoptions(linewidth=220, precision=8, suppress=True)
sols = eval(open("work/q0/lin8.real").read().strip().rstrip(":").replace("^", "**"))[1][1]
names = ["z", "mFGG", "lGG", "N", "omF", "mu"]
pts = []
for r in sols:
    v = {n: float((Fraction(x) + Fraction(y)) / 2) for n, (x, y) in zip(names, r)}
    if v["mu"] > 0 and v["N"] > 0:
        pts.append(v)
K, sign = int(sys.argv[1]), int(sys.argv[2])
v = pts[K - 1]; nu = v["N"] ** 0.5
print(f"helix {K}: mu={v['mu']:.9f} nu={nu:.9f} omF={v['omF']:.9f} lGG={v['lGG']:.9f} mFGG={v['mFGG']:.9f}", flush=True)
x = np.array([v["mu"], v["omF"], v["lGG"]]); lam = 1j * nu
for qR in (0.001, 0.002, 0.004, 0.007, 0.01, 0.014, 0.02, 0.03, 0.045, 0.07, 0.1, 0.15, 0.2, 0.3):
    T = LC.Tracker(7); T.ref_lam = lam
    def fun(y):
        z = np.array([y[0], 0.0, sign * qR, y[1], 0.0, 0.0, y[2]])
        try:
            g = T.G(z)
        except Exception:
            return np.full(7, 10.0)
        return g if np.all(np.isfinite(g)) else np.full(7, 10.0)
    s = least_squares(fun, x, xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=120, x_scale='jac')
    g = fun(s.x); rk, hF, lamn, n5 = T.last
    print(f"  q={sign * qR:+.3f}i: |G|={np.linalg.norm(g):.2e} (start {np.linalg.norm(fun(x)):.2e})  t={s.x[0]:.8f} omF={s.x[1]:.8f} lGG={s.x[2]:.8f}  hF={hF:.6f} lambda={lamn:.6f} rank5={rk} |r5|={n5:.2e}", flush=True)
    if np.linalg.norm(g) < 1e-8:
        z = np.array([s.x[0], 0.0, sign * qR, s.x[1], 0.0, 0.0, s.x[2]])
        xx, tau, ev, lamn, vv = T.state(z)
        r5, rk, c5, nb, cons = LP.level5(xx, vv)
        print(f"     eigenvalues of dD: {np.sort_complex(ev)}")
        print(f"     level-5 constants (hFFFF, mFFF, mFFG, mFGG, mGGG) = {c5.real}", flush=True)
        x = s.x; lam = lamn
    else:
        print("     not converged; stop"); break
