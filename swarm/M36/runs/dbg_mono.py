import jetsys, sys
import numpy as np
sys.path.insert(0, 'swarm/M36')
from mono import Tracker, loop_path
X0 = np.load('swarm/M36/runs/s9_seed2.npz')['X'][1].astype(complex)
tk = Tracker(X0)
X0, nr, first, ok = tk.newton(X0)
base = tk.triple(X0).copy()
rng = np.random.default_rng(5)
src = int(rng.integers(1))
path = loop_path(base, rng, 0.3)
lev = tk.sv.lev
lowm = (lev >= 3) & (lev <= 6); highm = lev >= 7
lam = tk.lam
X = X0.copy(); t = 0.0; dt = 0.01; last = 0
nfail = 0
for step in range(3000):
    tn = min(1.0, t + dt)
    Xp = X.copy(); tk.setpar(Xp, path(tn))
    Xn, nr, first, ok = tk.newton(Xp, maxit=8)
    if ok:
        X, t = Xn, tn; nfail = 0
        hn = np.linalg.norm(X[highm] / lam ** (lev[highm] - 1.0))
        if hn > 30:
            X, okc = tk.recentre(X)
        if t - last > 0.02 or t > 0.40:
            last = t
            Pv = 2 * X[tk.S.ic[(0, 2, 0)]]; u11 = X[tk.S.iu[0][(1, 0, 0)]]
            print('t %.4f dt %.1e low %.2e high %.2e cond %.1e first %.1e  P %.3f%+.3fi u11 %.3f%+.3fi' % (t, dt, np.linalg.norm(X[lowm] / lam ** (lev[lowm] - 1.0)), np.linalg.norm(X[highm] / lam ** (lev[highm] - 1.0)), tk.cond, first, Pv.real, Pv.imag, u11.real, u11.imag), flush=True)
        if first < 1e-3 * (1 + np.linalg.norm(X[tk.cols] / tk.csp)):
            dt = min(dt * 1.5, 0.02)
        if t >= 1.0:
            print('loop closed'); break
    else:
        nfail += 1
        dt *= 0.5
        if dt < 1e-7:
            print('  give up at t %.6f nr %.1e first %s' % (tn, nr, first)); break
