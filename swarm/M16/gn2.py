"""Gauss-Newton (exact Jacobian incl. dP F, dtrue.py) for the level-(L+1) conditions c_rel on the gauge-fixed Z_L,
with backtracking and Newton projection onto Z_L.  usage: gn2.py jet_L{L}.npy L its tag"""
import sys, time
import numpy as np
from vj import Stage
from cont import newton, cosines, strain_norms
from cgn import gnorm, sigma
from dtrue import dtrue
f, L, its, tag = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
S, Sn = Stage(L), Stage(L + 1)
X = gnorm(S, np.load(f)); t0 = time.time()
dtrue(S, Sn, X); c, D, T, cs = dtrue.cn, dtrue.Dn, dtrue.T, dtrue.cs
print(f"[{tag}] start |c|n {np.linalg.norm(c):.3e} sigma {sigma(S, X):.4f}", flush=True)
for it in range(its):
    U, s, Vt = np.linalg.svd(D, full_matrices=False)
    r = int((s > 1e-12 * s[0]).sum())
    v = Vt[:r].T @ ((U[:, :r].T @ c) / s[:r])
    dX = -cs * (T @ v)
    nc = np.linalg.norm(c); best = None
    for frac in (1.0, 0.5, 0.25, 0.1, 0.03, 0.01):
        Y, ok, hist = newton(S, X + frac * dX, maxit=10, tol=1e-12)
        if not ok:
            continue
        Y = gnorm(S, Y)
        dtrue(S, Sn, Y); c2, D2 = dtrue.cn, dtrue.Dn
        if np.linalg.norm(c2) < nc:
            best = (frac, Y, c2, D2, dtrue.T); break
    if best is None:
        print(f"[{tag}] it {it}: no decrease (|c|n {nc:.3e}, |GN step| {np.linalg.norm(v):.1e})", flush=True); break
    frac, X, c, D, T = best
    sn = strain_norms(S, X); cc = cosines(S, X)
    print(f"[{tag}] it {it}: frac {frac} |c|n {np.linalg.norm(c):.3e} |step| {frac * np.linalg.norm(v):.1e} sigma "
          f"{sigma(S, X):.4f} strain0 {sn[0]:.2e} cos/sin {np.round(cc, 3)} sv min {s[r - 1] / s[0]:.1e} "
          f"max|X_L| {np.abs(X[S.collev == L]).max():.1e} [{time.time() - t0:.0f}s]", flush=True)
    np.save(f"swarm/M16/runs/{tag}_gn2_L{L}.npy", X)
    if np.linalg.norm(c) < 1e-12:
        break
