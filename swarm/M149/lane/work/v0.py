"""Explore the invariant set of R0 under the chart flow: solve D^k R0 = 0, k=1..K, at real points (float)."""
import sys; sys.path.insert(0, 'work')
import numpy as np, num, ser
from num import ALL, CONST
from scipy.optimize import least_squares
np.set_printoptions(linewidth=220, precision=4, suppress=True)
seed = int(sys.argv[1]); Ks = [int(k) for k in sys.argv[2].split(",")]; nstart = int(sys.argv[3])
rng = np.random.default_rng(seed)
om, omF, omG, lFG, lGG = rng.uniform(0.5, 1.5), *rng.normal(size=4)
def build(z):
    t, X, cR, cI, uR, uI, eI, hF, hFF, lFF = z
    c = cR + 1j * cI; x = 2 * cR - X
    P = np.array([t, c, np.conj(c), x + 1j * om * t, uR + 1j * uI, uR - 1j * uI, 1j * eI])
    cs = dict.fromkeys(CONST, 0.0); cs.update(dl=-2j * om, hF=hF, hFF=hFF, lFF=lFF, omF=omF, omG=omG, lFG=lFG, lGG=lGG)
    return P, np.array([cs[k] for k in CONST], dtype=complex)
def resid(z, K):
    P, cv = build(z)
    X = ser.flow_series(P, cv, K)
    r = ser.seval(num.ROWS[0], X, cv, K)
    return r[1:].real, X
def f(z, K):
    return resid(z, K)[0]
print("consts om,omF,omG,lFG,lGG:", om, omF, omG, lFG, lGG)
for K in Ks:
    for st in range(nstart):
        z0 = np.concatenate([[rng.uniform(0.5, 1.5), rng.normal() * 0.5], rng.normal(size=5) * 0.7, rng.normal(size=3)])
        try:
            sol = least_squares(f, z0, args=(K,), method='trf', xtol=1e-14, ftol=1e-14, gtol=1e-14, max_nfev=200)
        except Exception as ex:
            print("fail", ex); continue
        z = sol.x
        if abs(z[0]) < 1e-3 or z[0] < 0 or (z[2]**2 + z[3]**2) < 1e-6:
            print(f"K={K} start {st}: degenerate t or c", z[:4]); continue
        r, X = resid(z, K + 3)
        P, cv = build(z)
        s = np.linalg.svd(sol.jac, compute_uv=False)
        print(f"K={K} st={st} cost={sol.cost:.1e} t={z[0]:.3f} X=t'/2t={z[1]:.4f} |D|={abs(num.Dvec(np.concatenate([P, cv]))).max():.3f} hF={z[7]:.3f}")
        print("     taylor coefs of R0 (k=1..K+3):", r)
        print("     jac sv:", s)
