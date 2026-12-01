"""First test, part 3 (faster variant of helix_branch.py): residuals I^(k)(0)/k! scaled by 2^-k, K = 18, few LM steps.
A zero found at K = 18 is then tested against the constraints up to K = 30 (unscaled).
Run: swarm/sw run X59 swarm/X59/brief/helix_branch2.py"""
import sys, runpy, time
import numpy as np
from multiprocessing import Pool
from scipy.optimize import least_squares
sys.argv = ['local_flow.py', '18', '0', '1']
g = runpy.run_path('/home/d92/Code/mhd/swarm/X59/brief/local_flow.py', run_name='lf')
resid18, series = g['resid'], g['series']
sys.argv = ['local_flow.py', '30', '0', '1']
g30 = runpy.run_path('/home/d92/Code/mhd/swarm/X59/brief/local_flow.py', run_name='lf30')
resid30 = g30['resid']
W = np.array([0.5 ** k for k in range(1, 20)] + [1.0])


def rs(x):
    return resid18(x) * W


def jac(f, x, h=1e-5):
    r0 = f(x)
    J = np.zeros((len(r0), 17))
    for i in range(17):
        e = np.zeros(17); e[i] = h
        J[:, i] = (f(x + e) - f(x - e)) / (2 * h)
    return J


xh = np.zeros(17)
xh[4] = 1.0
xh[8], xh[9] = 1.0, 0.3
xh[14], xh[15] = 0.7, -0.4
J = jac(rs, xh)
U, sv, Vt = np.linalg.svd(J)
rk = int(np.sum(sv > 1e-6 * sv[0]))
ker = Vt[rk:]
hel = np.zeros((4, 17)); hel[0, 8] = hel[1, 9] = hel[2, 14] = hel[3, 15] = 1
P = ker.T @ ker
Ph = hel.T @ np.linalg.pinv(hel @ hel.T) @ hel
M = P - Ph @ P
w, V = np.linalg.eigh((M + M.T) / 2)
extra = V[:, w > 0.5].T
print("scaled K=18: rank %d, kernel %d, extra directions %d" % (rk, ker.shape[0], extra.shape[0]), flush=True)


def one(args):
    k, t, sgn = args
    v = extra[k] if k < len(extra) else np.random.default_rng(k).normal(size=len(extra)) @ extra
    v = v / np.linalg.norm(v)
    x0 = xh + sgn * t * v
    t1 = time.time()
    sol = least_squares(rs, x0, method='lm', xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=17 * 18 * 8)
    c, env = series(sol.x)
    nh = abs(c[0].real) + np.max(np.abs(c[1:6]))
    r30 = np.linalg.norm(resid30(sol.x))
    return k, t, sgn, np.linalg.norm(sol.fun), r30, nh, np.round(sol.x, 4), time.time() - t1


jobs = [(k, t, s) for k in range(len(extra) + 3) for t in (0.05,) for s in (1, -1)]
with Pool(8) as pool:
    for k, t, sgn, r, r30, nh, x, dt in pool.imap_unordered(one, jobs):
        tag = ('helix' if nh < 1e-7 else 'NON-HELIX ZERO') if r < 1e-10 else 'no zero'
        print("dir %d step %+.2f: |F18 scaled| %.1e  |F30| %.1e  %s (non-helix size %.2e)  x %s  [%.0fs]" % (
            k, sgn * t, r, r30, tag, nh, x, dt), flush=True)
print("DONE")
