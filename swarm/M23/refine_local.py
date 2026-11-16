"""Refine a point from search_local.py with Levenberg-Marquardt (MINPACK), then test it on finer/longer data.
usage: refine_local.py file.json index [rounds]
"""
import sys, json, time, warnings
import numpy as np
from scipy.optimize import least_squares
import flow_np as F
warnings.filterwarnings('ignore'); np.seterr(all='ignore')
data = json.load(open(sys.argv[1])); rec = data[int(sys.argv[2])]
rounds = int(sys.argv[3]) if len(sys.argv) > 3 else 6
CIDX = [0, 1, 2, 3, 4, 6, 7, 8]
COLS = list(range(7)) + [7 + i for i in CIDX]
y = np.array(rec['y']); c = np.array(rec['c'])
x = np.concatenate([y, c[CIDX]])
def unpack(x):
    c = np.zeros(9); c[CIDX] = x[7:]
    return x[:7], c
def mk(delta, nstep, every):
    def fres(x):
        y, c = unpack(x)
        r = F.residual(y, c, delta=delta, nstep=nstep, every=every, jac=False)
        return np.where(np.isfinite(r), r, 1e8)
    def fjac(x):
        y, c = unpack(x)
        r, J = F.residual(y, c, delta=delta, nstep=nstep, every=every)
        return np.where(np.isfinite(J[:, COLS]), J[:, COLS], 0.0)
    return fres, fjac
fres, fjac = mk(0.5, 48, 4)
t0 = time.time()
for r in range(rounds):
    sol = least_squares(fres, x, jac=fjac, method='lm', x_scale='jac', max_nfev=400, xtol=1e-15, ftol=1e-15, gtol=1e-15)
    x = sol.x
    y, c = unpack(x)
    J = fjac(x)
    sv = np.linalg.svd(J / np.maximum(np.linalg.norm(J, axis=0), 1e-300), compute_uv=False)
    print('round %d: res=%.3e speed=%.3e xmax=%.2f nfev=%d  smallest scaled sv: %.1e %.1e %.1e  t=%.0fs' % (
        r, np.linalg.norm(sol.fun), np.linalg.norm(F.rhs(y, c, False)), np.max(np.abs(x)), sol.nfev, sv[-1], sv[-2], sv[-3],
        time.time() - t0), flush=True)
    if np.linalg.norm(sol.fun) < 1e-13 or sol.nfev < 5:
        break
print('state y =', np.array2string(y, precision=10)); print('const c =', np.array2string(c, precision=10))
for (delta, nstep, every) in ((0.5, 96, 8), (0.8, 160, 8), (1.2, 240, 8)):
    f2, _ = mk(delta, nstep, every)
    rr = f2(x)
    print('test delta=%.1f nstep=%d: max|Xi| = %.3e' % (delta, nstep, np.max(np.abs(rr))))
rec2 = dict(rec); rec2['y'] = y.tolist(); rec2['c'] = c.tolist(); rec2['res'] = float(np.linalg.norm(sol.fun))
json.dump([rec2], open(sys.argv[1].replace('.json', '_ref%s.json' % sys.argv[2]), 'w'))
