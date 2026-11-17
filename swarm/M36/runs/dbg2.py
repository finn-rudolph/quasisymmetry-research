import jetsys, sys
import numpy as np
sys.path.insert(0, 'swarm/M36')
import mono
from mono import Tracker, loop_path
X0 = np.load('swarm/M36/runs/s9_seed2.npz')['X'][1].astype(complex)
tk = Tracker(X0)
X0, nr, first, ok = tk.newton(X0)
base = tk.triple(X0).copy()
rng = np.random.default_rng(5)
src = int(rng.integers(1))
path = loop_path(base, rng, 0.3)
# instrument newton
orig = tk.newton
cnt = [0]
def newton(X, maxit=6, tol=1e-11):
    Xn, nr, first, ok = orig(X, maxit, tol)
    cnt[0] += 1
    if not ok or (first is not None and first > 0.3 * (1 + np.linalg.norm(X[tk.cols] / tk.csp))):
        if False:
            sc = 1 + np.linalg.norm(X[tk.cols] / tk.csp)
            print('  newton call %d: ok %s nr %.2e first %s sc %.2e cond %.1e tl %.1e' % (cnt[0], ok, nr, first, sc, tk.cond, max(tol, 3e-14 * sc ** 2)), flush=True)
    return Xn, nr, first, ok
tk.newton = newton
X1, t, nst, ok = tk.track(X0, path)
print('end: t %.5f steps %d ok %s' % (t, nst, ok))
