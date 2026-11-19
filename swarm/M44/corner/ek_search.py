"""M44 corner, order 5: multistart least squares for real common zeros of the conditions E_k (k = 0..KN), i.e. base
profiles (points of the order-3 flow, normalised g = g' = 1) on which the order-5 relation vanishes identically.

Unknowns x = (g2, y, P1, mu, kappa), o5 = (a2, c2, P2); residual F_k = E_k(x; o5) / (row norm of the 4 parts).
A genuine solution has F_k = 0 for ALL k: we fit rows 0..KN and test rows KN+1..KC (not fitted).
Trivial component (not a solution with g'' != 0): g2 = 0, P1 = 0, mu = 1/2.  Reported: distance to it.
usage: ek_search.py nstart seed [KN=9] [scale=3]
"""
import sys, pickle
import numpy as np
from scipy.optimize import least_squares

nstart, seed = int(sys.argv[1]), int(sys.argv[2])
KN = int(sys.argv[3]) if len(sys.argv) > 3 else 9
scale = float(sys.argv[4]) if len(sys.argv) > 4 else 3.0
ek = pickle.load(open('ek.pkl', 'rb'))
KC = len(ek) - 1
EX = []; CO = []
for k in range(KC + 1):
    ex4, co4 = [], []
    for part in ek[k]:
        keys = list(part.keys())
        ex4.append(np.array(keys, dtype=np.int64).reshape(-1, 5))
        co4.append(np.array([float(part[q]) for q in keys]))
    EX.append(ex4); CO.append(co4)
MAXD = 16


def Mmat(x, kmax):
    pw = np.ones((5, MAXD + 1))
    for j in range(5):
        pw[j, 1:] = np.cumprod(np.full(MAXD, x[j]))
    M = np.zeros((kmax + 1, 4))
    for k in range(kmax + 1):
        for j in range(4):
            ex = EX[k][j]
            if len(ex):
                mon = pw[0, ex[:, 0]] * pw[1, ex[:, 1]] * pw[2, ex[:, 2]] * pw[3, ex[:, 3]] * pw[4, ex[:, 4]]
                M[k, j] = CO[k][j] @ mon
    return M


def resid(v, kmax):
    M = Mmat(v[:5], kmax)
    rn = np.linalg.norm(M, axis=1)
    rn[rn == 0] = 1.0
    return (M @ np.concatenate([[1.0], v[5:]])) / rn


rng = np.random.default_rng(seed)
hits = []
best = []
for st in range(nstart):
    x0 = rng.normal(size=5) * scale * np.exp(rng.normal(size=5) * 0.7)
    M = Mmat(x0, KN)
    rn = np.linalg.norm(M, axis=1); rn[rn == 0] = 1
    o5 = np.linalg.lstsq(M[:, 1:] / rn[:, None], -M[:, 0] / rn, rcond=None)[0]
    v0 = np.concatenate([x0, o5])
    try:
        sol = least_squares(resid, v0, args=(KN,), method='lm', xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=4000)
    except Exception:
        continue
    v = sol.x
    nr = np.linalg.norm(sol.fun)
    x = v[:5]
    dtriv = np.sqrt(x[0] ** 2 + x[2] ** 2 + (x[3] - 0.5) ** 2)
    best.append((nr, dtriv))
    if nr < 1e-9 and np.all(np.isfinite(v)) and np.max(np.abs(v)) < 1e6:
        rc = resid(v, KC)
        s4 = np.linalg.svd(Mmat(x, KC) / np.linalg.norm(Mmat(x, KC), axis=1)[:, None], compute_uv=False)
        hits.append((x, v[5:], nr, np.linalg.norm(rc[KN + 1:]), dtriv, s4[-1] / s4[0]))
        print(f'start {st}: |F(0..{KN})|={nr:.1e} |F({KN + 1}..{KC})|={np.linalg.norm(rc[KN + 1:]):.1e} dist_trivial={dtriv:.2e} '
              f'x={np.array2string(x, precision=5)} o5={np.array2string(v[5:], precision=4)} s4/s1={s4[-1] / s4[0]:.1e}', flush=True)
best = np.array(best)
print(f'{nstart} starts (seed {seed}, KN={KN}): converged to |F| < 1e-9: {len(hits)}; of these away from the trivial component '
      f'(dist > 1e-3): {sum(1 for h in hits if h[4] > 1e-3)}; genuine (unfitted rows < 1e-6 and dist > 1e-3): '
      f'{sum(1 for h in hits if h[4] > 1e-3 and h[3] < 1e-6)}')
qs = np.quantile(best[:, 0], [0.0, 0.01, 0.1, 0.5])
print('final |F| quantiles (min, 1%, 10%, median):', np.array2string(qs, precision=3))
