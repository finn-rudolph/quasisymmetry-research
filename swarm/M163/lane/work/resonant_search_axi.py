"""As resonant_search.py, but on the axisymmetric symmetric Killing data: sigma = dl*t + 4c = 0 (zero torsion, u = v = 0).
Unknowns: c (then dl = -4c/T0), omF, lGG, mFGG, mu, x, y.   Usage: pyenv/bin/python work/resonant_search_axi.py T0 [seed] [ntries]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.optimize import fsolve
from resonant import Num
T0 = float(sys.argv[1]); seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1; ntries = int(sys.argv[3]) if len(sys.argv) > 3 else 40
N = Num(); rnd = np.random.default_rng(seed)
def parts(z):
    c, omF, lGG, mFGG, mu, x, y = z
    dl = -4 * c / T0
    v = N.killing(T0, c, dl, omF, lGG, mFGG)
    L = N.Lam(v); C = N.C(v)
    ep = np.array([1, x, -x, -dl / 2, y, -y, 0.0])
    return v, L, C, ep
def F(z):
    v, L, C, ep = parts(z)
    Le = L @ ep; LLe = L @ Le; r = LLe - z[4] * ep
    sc = np.linalg.norm(C, axis=1)
    return np.array([r[0], r[1], r[4], C[0] @ ep / sc[0], C[1] @ ep / sc[1], C[3] @ ep / sc[3], C[1] @ Le / (sc[1] * (1 + np.linalg.norm(Le)))])
found = []
for k in range(ntries):
    c, omF, lGG, mFGG = rnd.uniform(-2, 2, 4)
    if abs(c) < 0.05: continue
    dl = -4 * c / T0
    v = N.killing(T0, c, dl, omF, lGG, mFGG); L = N.Lam(v)
    b = np.zeros((3, 7)); b[0, 0] = 1; b[0, 3] = -dl / 2; b[1, 1] = 1; b[1, 2] = -1; b[2, 4] = 1; b[2, 5] = -1
    M = np.array([(L @ L @ b[j])[[0, 1, 4]] for j in range(3)]).T
    w, V = np.linalg.eig(M)
    for j in range(3):
        if abs(w[j].imag) > 1e-9 or abs(V[0, j]) < 1e-6: continue
        e = (V[:, j] / V[0, j]).real
        z0 = np.array([c, omF, lGG, mFGG, w[j].real, e[1], e[2]])
        try:
            z, info, ier, msg = fsolve(F, z0, full_output=True, xtol=1e-13, maxfev=500)
        except Exception:
            continue
        res = np.abs(F(z)).max()
        if ier == 1 and res < 1e-9 and abs(z[0]) > 1e-3 and abs(z[4]) > 1e-6 and np.abs(z).max() < 1e4:
            if not any(np.allclose(z, q, rtol=1e-6, atol=1e-8) for q in found):
                found.append(z)
                print("FOUND  c=%.13g (dl=%.13g) omF=%.13g lGG=%.13g mFGG=%.13g mu=%.13g x=%.13g y=%.13g   residual %.1e" % (z[0], -4 * z[0] / T0, *z[1:], res), flush=True)
print("%d distinct solutions for T0=%g (axisymmetric)" % (len(found), T0))
