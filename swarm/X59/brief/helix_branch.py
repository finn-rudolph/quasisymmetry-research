"""First test, part 3: do non-helical local solutions branch off the helices?  From a helix, step along the extra
kernel directions of the constraint Jacobian (local_flow.py's map, K = 24, overdetermined: 26 equations, 17 unknowns),
then Levenberg-Marquardt.  A zero that is not a helix (Re p(0) != 0 or p'(0) != 0) is a non-helical local solution.
Float64, evidence only.  Run: swarm/sw run X59 swarm/X59/brief/helix_branch.py"""
import sys, runpy, time
import numpy as np
from multiprocessing import Pool
sys.argv = ['local_flow.py', '24', '0', '1']
g = runpy.run_path('/home/d92/Code/mhd/swarm/X59/brief/local_flow.py', run_name='lf')
resid, series = g['resid'], g['series']
from scipy.optimize import least_squares


def jac(x, h=1e-5):
    r0 = resid(x)
    J = np.zeros((len(r0), 17))
    for i in range(17):
        e = np.zeros(17); e[i] = h
        J[:, i] = (resid(x + e) - resid(x - e)) / (2 * h)
    return J


xh = np.zeros(17)
xh[4] = 1.0
xh[8], xh[9] = 1.0, 0.3
xh[14], xh[15] = 0.7, -0.4
J = jac(xh)
U, sv, Vt = np.linalg.svd(J)
ker = Vt[8:]                                   # 9-dim kernel (rank 8)
hel = np.zeros((4, 17)); hel[0, 8] = hel[1, 9] = hel[2, 14] = hel[3, 15] = 1
# extra kernel directions: orthogonal complement of the helix directions inside the kernel
P = ker.T @ ker
Ph = hel.T @ np.linalg.pinv(hel @ hel.T) @ hel
M = P - Ph @ P
w, V = np.linalg.eigh((M + M.T) / 2)
extra = V[:, w > 0.5].T
print("rank %d, kernel dim %d, extra directions %d" % (int(np.sum(sv > 1e-6 * sv[0])), ker.shape[0], extra.shape[0]), flush=True)
for v in extra:
    print("  extra direction:", np.round(v, 3), flush=True)


def one(args):
    k, t, sgn = args
    v = extra[k % len(extra)] if k < len(extra) else np.random.default_rng(k).normal(size=len(extra)) @ extra
    v = v / np.linalg.norm(v)
    x0 = xh + sgn * t * v
    t1 = time.time()
    sol = least_squares(resid, x0, method='lm', xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=17 * 18 * 25)
    c, env = series(sol.x)
    helix = abs(c[0].real) < 1e-7 and np.max(np.abs(c[1:8])) < 1e-7 and np.max(np.abs(sol.x[[10, 11, 12, 13, 16]])) < 1e-7
    nh = abs(c[0].real) + np.max(np.abs(c[1:8]))
    return k, t, sgn, np.linalg.norm(sol.fun), helix, nh, np.round(sol.x, 4), time.time() - t1


jobs = [(k, t, s) for k in range(len(extra) + 3) for t in (0.05, 0.2) for s in (1, -1)]
with Pool(8) as pool:
    for k, t, sgn, r, helix, nh, x, dt in pool.imap_unordered(one, jobs):
        print("dir %d step %+.2f: |F| %.1e  %s  (non-helix size %.2e)  x %s  [%.0fs]" % (
            k, sgn * t, r, 'helix' if helix else ('NON-HELIX ZERO' if r < 1e-9 else 'no zero'), nh, x, dt), flush=True)
print("DONE")
