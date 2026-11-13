"""Curves g(t) = Re(c1 e^{it}) + Re(c2 e^{2it}) (class II, K=2): space T(g) of Killing fields xi=(w,v) with
xi(g).g' = const. Search for curves with dim T >= 2 (needed for non-Killing motions of congruent field lines)."""
import numpy as np
from scipy.optimize import minimize
rng = np.random.default_rng(0)

def M(p):
    c = {1: p[0:3] + 1j * p[3:6], 2: p[6:9] + 1j * p[9:12]}
    c[-1], c[-2] = np.conj(c[1]), np.conj(c[2]); rows = []
    for m in range(1, 5):
        P = sum(1j * l * np.cross(c[k], c[l]) for k in c for l in c if k + l == m)
        if np.isscalar(P): P = np.zeros(3, complex)
        V = 1j * m * c[m] if m in c else np.zeros(3, complex)
        r = np.concatenate([P, V]); rows += [r.real, r.imag]
    return np.array(rows)

def obj(p, k):
    q = p / np.linalg.norm(p[6:12])
    s = np.linalg.svd(M(q), compute_uv=False)
    pen = max(0.0, 0.3 - np.linalg.norm(q[0:6])) ** 2      # keep both harmonics
    return np.sum(s[6 - k:] ** 2) + 10 * pen

for k in (1, 2):
    found = []
    for i in range(60):
        r = minimize(obj, rng.normal(size=12), args=(k,), method="BFGS", options=dict(gtol=1e-12, maxiter=2000))
        if r.fun < 1e-12:
            q = r.x / np.linalg.norm(r.x[6:12]); c1, c2 = q[0:3] + 1j * q[3:6], q[6:9] + 1j * q[9:12]
            sv = np.linalg.svd(np.array([c1.real, c1.imag, c2.real, c2.imag]), compute_uv=False)
            found.append((np.round(np.linalg.svd(M(q), compute_uv=False), 5), np.round(sv, 4), abs(np.sum(c1 * c1)), abs(np.sum(c2 * c2)), abs(np.sum(c1 * c2)), abs(np.vdot(c1, c2))))
    print(f"dim T >= {k}: {len(found)}/60 minima reach zero")
    for f in found[:6]: print("   sv(M) =", f[0], " span sv =", f[1], f" |c1.c1|={f[2]:.3f} |c2.c2|={f[3]:.3f} |c1.c2|={f[4]:.3f} |c1bar.c2|={f[5]:.3f}")
