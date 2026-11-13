"""Promote a jets3d solution of degree n to degree n+1, n+2, ...: embed (new coefficients zero or small random),
re-solve, report residual, how far the old coefficients moved, and diagnostics.
usage: jets3d_promote.py file.npy K n nmax [class] [level] [ntries] [pinorm] [amp or None] [fix 0|1]"""
import sys, numpy as np, jax.numpy as jnp
from jets3d import J3, lm
f, K, n, nmax = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
cls = int(sys.argv[5]) if len(sys.argv) > 5 else 1; strong = int(sys.argv[6]) if len(sys.argv) > 6 else 1
ntries = int(sys.argv[7]) if len(sys.argv) > 7 else 3
pinorm = float(sys.argv[8]) if len(sys.argv) > 8 else 0.0
amp = eval(sys.argv[9]) if len(sys.argv) > 9 else None
fix = (sys.argv[10] != "0") if len(sys.argv) > 10 else True
th = np.load(f); S = J3(K, n, fix, cls, strong, pinorm); rng = np.random.default_rng(0)
if amp is None: amp = S.diag(th)['amps']
S.amp = np.array(amp)
print(f"n={n}: res={float(np.linalg.norm(S.res(jnp.asarray(th)))):.2e}", S.diag(th), flush=True)
while n < nmax:
    S2 = J3(K, n + 1, fix, cls, strong, pinorm)
    if amp is not None: S2.amp = np.array(amp)
    co = th[:S.ncoef].reshape(3, S.nb, -1); co2 = np.zeros((3, S2.nb, len(S2.mon)))
    pos = {m: i for i, m in enumerate(S2.mon)}
    for i, m in enumerate(S.mon): co2[:, :, pos[m]] = co[:, :, i]
    base = np.concatenate([co2.ravel(), th[S.ncoef:], np.zeros(S2.nlam - S.nlam)])
    new = np.ones(S2.nth, bool); 
    for i, m in enumerate(S.mon): new.reshape(-1)[:S2.ncoef].reshape(3, S2.nb, -1)[:, :, pos[m]] = False
    best = None
    for t in range(ntries):
        th0 = base + (0.0 if t == 0 else 0.3) * rng.normal(size=S2.nth) * new
        th2, f2 = lm(S2, th0, maxit=400, stall=80)
        old = np.concatenate([th2[:S2.ncoef].reshape(3, S2.nb, -1)[:, :, [pos[m] for m in S.mon]].ravel()])
        move = np.linalg.norm(old - th[:S.ncoef]) / np.linalg.norm(th[:S.ncoef])
        print(f"  n={n+1} try {t}: res={f2:.2e} moved(old coefs)={move:.2e}", flush=True)
        if best is None or f2 < best[1]: best = (th2, f2, move)
        if f2 < 1e-11: break
    th, S, n = best[0], S2, n + 1
    d = S.diag(th); Jm = np.asarray(S.jac(jnp.asarray(th))); sv = np.linalg.svd(Jm, compute_uv=False)
    print(f"n={n}: res={best[1]:.2e} moved={best[2]:.2e} nullity={int(np.sum(sv < 1e-8 * sv[0]))}", d, flush=True)
    np.save(f.replace(".npy", f"_p{n}.npy"), th)
    if best[1] > 1e-8: print("  -> does not extend (residual stalls)"); break
