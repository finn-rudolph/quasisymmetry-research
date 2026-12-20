"""M295: NUMERICAL survey for four line-time harmonics (the open step of result.md §10 item 1).

Closed constant-speed curves with top harmonic 4: X_tau = sum_{k=+-1..+-4} d_k e^{ik tau}, d_4 = n+ = (1,-i,0),
harmonics 1..8 of |X_tau|^2 zero (8 is automatic).  For such a curve, the variations W (harmonics <= 4) with
  (i) W.X_tau constant in tau,  (ii) W_tau.X_tau constant in tau
always include X_tau.  K3 showed that at three harmonics only two one-parameter families admit a second solution.
Here, numerically (floating point, least squares): (1) random points of the constant-speed variety and the
dimension of the solution space of (i), (ii) there; (2) minimisation of the second-smallest singular value over
the variety, to find curves with a second variation, and their harmonic content.
This is numerical evidence only.  Exit status 0 when the survey finishes.
"""
import sys
import functools
import numpy as np
print = functools.partial(print, flush=True)
from scipy.optimize import least_squares

rng = np.random.default_rng(295)
K = 4
NP = np.array([1, -1j, 0])


def unpack(v):
    d = {K: NP.astype(complex)}
    for j, k in enumerate(range(1, K)):
        d[k] = v[6 * j:6 * j + 3] + 1j * v[6 * j + 3:6 * j + 6]
    for k in range(1, K + 1):
        d[-k] = np.conj(d[k])
    return d


def speed_harmonics(d):
    out = []
    for m in range(1, 2 * K):
        s = 0
        for j in range(-K, K + 1):
            k = m - j
            if j != 0 and k != 0 and abs(k) <= K:
                s = s + d[j] @ d[k]
        out.append(s)
    return np.array(out)


def resid(v):
    h = speed_harmonics(unpack(v))
    return np.concatenate([h.real, h.imag])


def kernel_matrix(d):
    """rows: harmonics m != 0 (|m| <= 2K) of W.X_tau and W_tau.X_tau; columns: complex coefficients w_k, k=-K..K"""
    rows = []
    for kind in (0, 1):
        for m in [mm for mm in range(-2 * K, 2 * K + 1) if mm != 0]:
            row = np.zeros(3 * (2 * K + 1), dtype=complex)
            for k in range(-K, K + 1):
                j = m - k
                if j == 0 or abs(j) > K:
                    continue
                fac = 1 if kind == 0 else 1j * k
                row[3 * (k + K):3 * (k + K) + 3] += fac * d[j]
            rows.append(row)
    return np.array(rows)


def sing(d):
    return np.linalg.svd(kernel_matrix(d), compute_uv=False)


def harmonic_norms(d):
    return [float(np.linalg.norm(d[k])) for k in range(1, K + 1)]


print("(1) random points of the constant-speed variety")
pts = []
for trial in range(20):
    v0 = rng.normal(size=6 * (K - 1)) * rng.uniform(0.2, 2)
    r = least_squares(resid, v0, xtol=1e-14, ftol=1e-14, gtol=1e-14, max_nfev=2000)
    if np.linalg.norm(resid(r.x)) < 1e-11:
        d = unpack(r.x)
        sv = sing(d)
        pts.append(r.x)
        if len(pts) <= 12:
            print(f"  point {len(pts)}: |speed residual| {np.linalg.norm(resid(r.x)):.1e}; |d_1..d_4| "
                  f"{np.round(harmonic_norms(d), 3)}; three smallest singular values {np.round(sv[-3:], 6)}")
print(f"  {len(pts)} points found; kernel dimension (singular values < 1e-8) at each: "
      f"{[int(np.sum(sing(unpack(v)) < 1e-8)) for v in pts]}")

print("(2) minimise the second-smallest singular value on the variety (penalty)")
found = []
for trial in range(10):
    v0 = pts[trial % len(pts)] + 0.3 * rng.normal(size=6 * (K - 1))

    def obj(v):
        d = unpack(v)
        sv = sing(d)
        scale = np.linalg.norm(np.concatenate([d[k] for k in range(1, K + 1)]))
        return np.concatenate([30 * resid(v), [sv[-2] / scale]])

    r = least_squares(obj, v0, xtol=1e-14, ftol=1e-14, gtol=1e-14, max_nfev=1500)
    d = unpack(r.x)
    sv = sing(d)
    if np.linalg.norm(resid(r.x)) < 1e-9 and sv[-2] < 1e-7:
        hn = harmonic_norms(d)
        found.append((hn, sv[-3:]))
        print(f"  trial {trial}: speed residual {np.linalg.norm(resid(r.x)):.1e}; |d_1..d_4| {np.round(hn, 4)}; "
              f"three smallest singular values {np.array2string(sv[-3:], precision=2)}")
print(f"  {len(found)} of 10 minimisations reached a curve with a second variation")
types = {}
for hn, _ in found:
    key = tuple(int(x > 1e-6) for x in hn)
    types[key] = types.get(key, 0) + 1
print(f"  harmonic support (which of d_1..d_4 are nonzero) of those curves: {types}")
print("DONE")
sys.exit(0)
