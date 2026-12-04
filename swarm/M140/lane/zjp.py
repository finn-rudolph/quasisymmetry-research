"""Real Z'_J = {D Phi = ... = D^J Phi = 0} (no condition on k), constants free, real elliptic chart (zj.py's
coordinates). Expected dims 10, 6, 2, -2, -6 (J = 1..5). Staged least squares (lsq.py); a zero-residual point for
J >= 4 would lie on an excess component (real exceptional constants). Usage: zjp.py n seed Jmax"""
import sys, time, json
import numpy as np
import zj, lsq

n, seed, Jmax = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
rng = np.random.default_rng(seed)
z = zj.random_starts(rng, n)
rows = []
for J in range(1, Jmax + 1):
    t0 = time.time()
    z, resn, ok = lsq.solve(lambda X: zj.residuals(X, J)[:, 1:], z, iters=60 if J < 3 else 150)
    fin = np.isfinite(resn)
    F, dg = zj.residuals(z, J, full=True)
    print("=== real Z'_%d: converged %d / %d (%.0f s); residual quantiles %s" % (
        J, ok.sum(), len(z), time.time() - t0, ' '.join('%.2e' % v for v in np.quantile(resn[fin], [0, 0.1, 0.5]))),
        flush=True)
    sym = np.abs(z[:, [1, 2, 5, 6, 10, 12]]).max(axis=1)
    for i in np.argsort(resn)[:5 if J >= 4 else 0]:
        print('  res %.2e |Da| %.2e Dk %+.2e sym %.1e hF %+.3f |z| %.1f' % (resn[i], dg['Da'][i], F[i, 0], sym[i],
              dg['hF'][i], np.linalg.norm(z[i])), flush=True)
    for i in np.nonzero(ok)[0]:
        rows.append(dict(J=J, z=z[i].tolist(), res=float(resn[i]), Da=float(dg['Da'][i]), sym=float(sym[i])))
    if J < Jmax:
        z = z[ok] if ok.sum() >= 4 else z[np.argsort(resn)[:max(4, ok.sum())]]
json.dump(rows, open('swarm/M140/lane/runs/zjp_seed%d.json' % seed, 'w'))
