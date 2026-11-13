"""Degree-3 curves g = sum_{k=1..3} Re(c_k e^{ikt}): twist space T(g) = {Killing xi: xi(g).g' = const}.
Search for curves with dim T >= 2 (BFGS on the two smallest singular values of the 12 x 6 condition matrix)."""
import numpy as np
from scipy.optimize import minimize
rng = np.random.default_rng(1); K = 3

def M(p):
    c = {k: p[6 * (k - 1):6 * (k - 1) + 3] + 1j * p[6 * (k - 1) + 3:6 * k] for k in range(1, K + 1)}
    for k in range(1, K + 1): c[-k] = np.conj(c[k])
    rows = []
    for m in range(1, 2 * K + 1):
        P = np.zeros(3, complex)
        for k in c:
            l = m - k
            if l in c: P = P + 1j * l * np.cross(c[k], c[l])
        V = 1j * m * c[m] if m in c else np.zeros(3, complex)
        r = np.concatenate([P, V]); rows += [r.real, r.imag]
    return np.array(rows)

def obj(p, k):
    q = p / np.linalg.norm(p)
    s = np.linalg.svd(M(q), compute_uv=False)
    amps = [np.linalg.norm(q[6 * j:6 * j + 6]) for j in range(K)]
    pen = sum(max(0.0, 0.15 - a) ** 2 for a in amps)          # keep all three harmonics
    return np.sum(s[6 - k:] ** 2) + 10 * pen

for k in (1, 2):
    res = []
    for i in range(80):
        r = minimize(obj, rng.normal(size=6 * K), args=(k,), method="BFGS", options=dict(gtol=1e-13, maxiter=4000))
        q = r.x / np.linalg.norm(r.x)
        span = np.linalg.svd(np.array([q[3 * j:3 * j + 3] for j in range(2 * K)]), compute_uv=False)
        res.append((r.fun, span[-1] / span[0], np.sum(np.linalg.svd(M(q), compute_uv=False) < 1e-6)))
    res = np.array(res); ok = res[:, 0] < 1e-12
    print(f"dim T >= {k}: {ok.sum()}/80 minima reach zero; of these planar (span ratio < 1e-5): {(res[ok, 1] < 1e-5).sum()},"
          f" non-planar: {(res[ok, 1] >= 1e-5).sum()}; dim T values: {sorted(set(res[ok, 2].astype(int)))};"
          f" smallest objective among non-planar minima: {res[res[:, 1] >= 1e-5, 0].min() if (res[:, 1] >= 1e-5).any() else None}")
