"""M295: NUMERICAL cross-check of the classification in Theorem K3 step 1 (result.md §3).

Random points of the variety of curves X_tau = sum_{k=+-1..+-3} d_k e^{ik tau} with d_3 = n+ = (1,-i,0) and
harmonics 1..5 of |X_tau|^2 zero (least squares from random starts).  Each point is normalised as in the proof
(d_2 = mu n+ + gamma e3, d_1 = A n+ + B n- + D e3; a shift tau -> tau + theta with the rotation by -3 theta about
e3 multiplies gamma, mu, A, B, D by e^{2i theta}, e^{-i theta}, e^{-2i theta}, e^{4i theta}, e^{i theta}; theta is
chosen with gamma >= 0), then assigned to F1, F2, F3a, F3b, F3c, F3d by the defining relations up to the
remaining symmetries (theta = pi, reflection z -> -z).  Also: the kernel dimension of (i), (ii) of K3 step 2.
Floating point; numerical evidence only.  Exit status 0 when every sampled point is in one of the six families.
"""
import functools
import sys
import numpy as np
from scipy.optimize import least_squares

print = functools.partial(print, flush=True)
rng = np.random.default_rng(3)
K = 3
NP, NM, E3 = np.array([1, -1j, 0]), np.array([1, 1j, 0]), np.array([0, 0, 1.0])


def unpack(v):
    d = {3: NP.astype(complex), 2: v[0:3] + 1j * v[3:6], 1: v[6:9] + 1j * v[9:12]}
    for k in (1, 2, 3):
        d[-k] = np.conj(d[k])
    return d


def resid(v):
    d = unpack(v)
    out = []
    for m in range(1, 6):
        s = sum(d[j] @ d[m - j] for j in range(-3, 4) if j != 0 and m - j != 0 and abs(m - j) <= 3)
        out.append(s)
    out = np.array(out)
    return np.concatenate([out.real, out.imag])


def kernel_dim(d):
    rows = []
    for kind in (0, 1):
        for m in [mm for mm in range(-6, 7) if mm != 0]:
            row = np.zeros(21, dtype=complex)
            for k in range(-3, 4):
                j = m - k
                if j == 0 or abs(j) > 3:
                    continue
                row[3 * (k + 3):3 * (k + 3) + 3] += (1 if kind == 0 else 1j * k) * d[j]
            rows.append(row)
    sv = np.linalg.svd(np.array(rows), compute_uv=False)
    return int(np.sum(sv < 1e-8 * sv[0]))


def coords(d):
    # d_2 = mu n+ + gamma e3 ; d_1 = A n+ + B n- + D e3  (n+.n- = 2)
    gamma = d[2] @ E3
    mu = (d[2] @ NM) / 2
    A, B, D = (d[1] @ NM) / 2, (d[1] @ NP) / 2, d[1] @ E3
    return gamma, mu, A, B, D


def classify(d, tol=1e-7):
    g, mu, A, B, D = coords(d)
    if abs(g) > tol:
        th = -np.angle(g) / 2
        g, mu, A, B, D = g * np.exp(2j * th), mu * np.exp(-1j * th), A * np.exp(-2j * th), B * np.exp(4j * th), D * np.exp(1j * th)
    g = g.real if abs(g.imag) < tol else g
    names = []
    if abs(g) < tol and abs(mu) < tol and abs(A - (-np.conj(D) ** 2 / 4)) < tol:
        names.append("F1")
    if abs(g) < tol and abs(mu) > tol and abs(abs(A) - 1) < tol and abs(D**2 - 4 * np.conj(mu) / mu) < tol:
        names.append("F2")
    if abs(g) > tol and abs(mu) < tol and abs(A) < tol and abs(D) < tol:
        names.append("F3a")
    if abs(g - 2) < tol and abs(mu) < tol and abs(A.imag) < tol and abs(D) < tol:
        names.append("F3b")
    if abs(g) > tol and abs(mu) > tol and 0 < g.real < 2 and abs(abs(mu) ** 2 * g.real**2 - (16 - g.real**4)) < 1e-6:
        # mu real (F3c) or imaginary (F3d) after the normalisation (theta = pi flips the sign of mu)
        if abs(mu.imag) < 1e-6 and abs(A + (1 + g.real**2 / 4)) < 1e-6:
            names.append("F3c")
        if abs(mu.real) < 1e-6 and abs(A - (1 + g.real**2 / 4)) < 1e-6:
            names.append("F3d")
    return names, (g, mu, A, B, D)


counts = {}
bad = 0
n = 0
for trial in range(200):
    v0 = rng.normal(size=12) * rng.uniform(0.1, 3)
    r = least_squares(resid, v0, xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=4000)
    if np.linalg.norm(resid(r.x)) > 1e-11:
        continue
    n += 1
    d = unpack(r.x)
    names, cs = classify(d)
    kd = kernel_dim(d)
    key = (tuple(names), kd)
    counts[key] = counts.get(key, 0) + 1
    if not names:
        bad += 1
        if bad <= 5:
            print(f"  UNCLASSIFIED point: gamma, mu, A, B, D = {np.round(cs, 6)}")
print(f"{n} points on the variety; (families matched, kernel dimension of (i),(ii)): {counts}")
print("every point lies in one of the six families" if bad == 0 else f"{bad} points unclassified")
sys.exit(0 if bad == 0 else 1)
