"""Multi-start least-squares search for non-helical local solutions of the vacuum third-order system (numpy).

Unknowns: state (k0, k1, P0, P1, P2, T0, T1) and constants (nu, b20, b11, b02, c30, c12, c03, j2) (c21 = 0: gauge).
Residual: Xi-hat sampled along the orbit of the reduced flow on [-delta, delta] (25 points).
usage: search_local.py nstarts seed [k1fix]
"""
import sys, time, json, warnings
import numpy as np
from scipy.optimize import least_squares
import flow_np as F
warnings.filterwarnings('ignore')
np.seterr(all='ignore')

nstarts = int(sys.argv[1]); seed = int(sys.argv[2])
k1fix = float(sys.argv[3]) if len(sys.argv) > 3 else None
delta = 0.5
rng = np.random.default_rng(seed)
CIDX = [0, 1, 2, 3, 4, 6, 7, 8]            # free constants (c21 fixed to 0)
YIDX = [0, 1, 2, 3, 4, 5, 6] if k1fix is None else [0, 2, 3, 4, 5, 6]
COLS = YIDX + [7 + i for i in CIDX]

def unpack(x):
    y = np.zeros(7); c = np.zeros(9)
    if k1fix is not None: y[1] = k1fix
    y[YIDX] = x[:len(YIDX)]; c[CIDX] = x[len(YIDX):]
    return y, c

def fres(x):
    y, c = unpack(x)
    r = F.residual(y, c, delta=delta, jac=False)
    return np.where(np.isfinite(r), r, 1e8)
def fjac(x):
    y, c = unpack(x)
    r, J = F.residual(y, c, delta=delta)
    J = J[:, COLS]
    return np.where(np.isfinite(J), J, 0.0)

out = []
t0 = time.time()
for it in range(nstarts):
    k0 = rng.uniform(0.6, 1.8); k1 = rng.normal(0, 0.3)
    P = rng.normal(0, 0.5, 3); T0 = rng.choice([-1, 1]) * rng.uniform(0.3, 1.5); T1 = rng.normal(0, 0.3)
    nu = rng.choice([-1, 1]) * rng.uniform(0.2, 1.5)
    y0 = np.array([k0, k1, P[0], P[1], P[2], T0, T1]); c0 = np.zeros(9); c0[CIDX] = np.concatenate([[nu], rng.normal(0, 1, 7)])
    x0 = np.concatenate([y0[YIDX], c0[CIDX]])
    try:
        sol = least_squares(fres, x0, jac=fjac, method='trf', x_scale='jac', max_nfev=300, xtol=1e-14, ftol=1e-14, gtol=1e-14)
    except Exception as ex:
        print(it, 'failed', str(ex)[:60]); continue
    y, c = unpack(sol.x)
    speed = float(np.linalg.norm(F.rhs(y, c, False)))
    rn = float(np.linalg.norm(sol.fun))
    out.append(dict(it=it, res=rn, speed=speed, y=y.tolist(), c=c.tolist(), nfev=int(sol.nfev), status=int(sol.status)))
    print('%3d res=%.2e speed=%.2e xmax=%.1f k0=%.3f k1=%.3f P0=%.3f T0=%.3f nu=%.3f nfev=%d t=%.0fs' % (
        it, rn, speed, float(np.max(np.abs(sol.x))), y[0], y[1], y[2], y[5], c[0], sol.nfev, time.time() - t0), flush=True)
json.dump(out, open('swarm/M23/runs/search_local_s%d_%s.json' % (seed, 'free' if k1fix is None else 'k1fix'), 'w'))
