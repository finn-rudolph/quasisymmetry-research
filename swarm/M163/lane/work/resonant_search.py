"""Search (floating point) for symmetric Killing data with a surviving nonzero mode pair (+lam, -lam).

Unknowns: c, omF, lGG, mFGG, mu, x, y   (t = T0 = +-1 and dl fixed);  e+ = b1 + x b2 + y b3 in V+ = T Fix(theta),
    b1 = (1,0,0,-dl/2,0,0,0), b2 = (0,1,-1,0,0,0,0), b3 = (0,0,0,0,1,-1,0).
Equations: Lam^2 e+ = mu e+ (components t, c, u), dR0.e+ = dR1.e+ = dR3.e+ = 0, dR1.(Lam e+) = 0.
Then e = e+ + Lam e+/lam (lam^2 = mu) and its mirror are eigenvectors of Lam for +-lam annihilated by dR0..dR3.

Usage: pyenv/bin/python work/resonant_search.py T0 dl [seed] [ntries]
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.optimize import fsolve
from resonant import Num

def setup(N, T0, dl):
    b = np.zeros((3, 7)); b[0, 0] = 1; b[0, 3] = -dl / 2; b[1, 1] = 1; b[1, 2] = -1; b[2, 4] = 1; b[2, 5] = -1
    def parts(z):
        c, omF, lGG, mFGG, mu, x, y = z
        v = N.killing(T0, c, dl, omF, lGG, mFGG)
        L = N.Lam(v); C = N.C(v)
        ep = b[0] + x * b[1] + y * b[2]
        Le = L @ ep; LLe = L @ Le
        return v, L, C, ep, Le, LLe
    def F(z):
        v, L, C, ep, Le, LLe = parts(z)
        mu = z[4]
        r = LLe - mu * ep
        sc = np.linalg.norm(C, axis=1)
        return np.array([r[0], r[1], r[4], C[0] @ ep / sc[0], C[1] @ ep / sc[1], C[3] @ ep / sc[3], C[1] @ Le / (sc[1] * (1 + np.linalg.norm(Le)))])
    return b, parts, F

if __name__ == "__main__":
    T0 = float(sys.argv[1]); dl = float(sys.argv[2])
    seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    ntries = int(sys.argv[4]) if len(sys.argv) > 4 else 40
    rnd = np.random.default_rng(seed)
    N = Num()
    b, parts, F = setup(N, T0, dl)
    found = []
    for k in range(ntries):
        c, omF, lGG, mFGG = rnd.uniform(-2, 2, 4)
        if abs(c) < 0.1:
            continue
        v = N.killing(T0, c, dl, omF, lGG, mFGG)
        L = N.Lam(v)
        # N3 = Lam^2 on V+ in the basis b (coordinates: t, c, u components)
        M = np.array([(L @ L @ b[j])[[0, 1, 4]] for j in range(3)]).T
        w, V = np.linalg.eig(M)
        for j in range(3):
            if abs(w[j].imag) > 1e-9 or abs(V[0, j]) < 1e-6:
                continue
            e = (V[:, j] / V[0, j]).real
            z0 = np.array([c, omF, lGG, mFGG, w[j].real, e[1], e[2]])
            try:
                z, info, ier, msg = fsolve(F, z0, full_output=True, xtol=1e-13, maxfev=400)
            except Exception as ex:
                continue
            res = np.abs(F(z)).max()
            if ier == 1 and res < 1e-9 and abs(z[0]) > 1e-3 and abs(z[4]) > 1e-6:
                if not any(np.allclose(z, q, rtol=1e-6, atol=1e-8) for q in found):
                    found.append(z)
                    print("FOUND  c=%.12g omF=%.12g lGG=%.12g mFGG=%.12g mu=%.12g x=%.12g y=%.12g   residual %.1e" % (*z, res), flush=True)
    print("%d distinct solutions for T0=%g dl=%g" % (len(found), T0, dl))
    np.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "resonant_T%+d_dl%g.npy" % (int(T0), dl)), np.array(found))
