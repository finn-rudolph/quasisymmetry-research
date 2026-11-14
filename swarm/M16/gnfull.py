"""undamped Gauss-Newton on c_rel over the gauge-fixed Z_L with backtracking (step fractions 1, 1/2, 1/4, ...),
projection back onto Z_L by Newton; logs |c|rel, sigma, invariants.  usage: gnfull.py jet_L{L}.npy L its tag"""
import sys, time
import numpy as np
from vj import Stage
from cont import newton, cosines
from cgn import cond_and_D, gnorm, sigma
f, L, its, tag = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
S, Sn = Stage(L), Stage(L + 1)
X = gnorm(S, np.load(f)); t0 = time.time()
c, D, T, cs = cond_and_D(S, Sn, X)
for it in range(its):
    U, s, Vt = np.linalg.svd(D)
    r = int((s > 1e-11 * s[0]).sum())
    v = Vt[:r].T @ ((U[:, :r].T @ c) / s[:r])
    dX = -cs * (T @ v)
    nc = np.linalg.norm(c); best = None
    for frac in (1.0, 0.5, 0.25, 0.125, 0.0625):
        Y, ok, hist = newton(S, X + frac * dX, maxit=10, tol=1e-12)
        if not ok:
            continue
        Y = gnorm(S, Y)
        c2, D2, T2, _ = cond_and_D(S, Sn, Y)
        if np.linalg.norm(c2) < nc:
            best = (frac, Y, c2, D2, T2); break
    if best is None:
        print(f"[{tag}] it {it}: no decrease along the GN direction (|c|rel {nc:.3e})", flush=True); break
    frac, X, c, D, T = best
    cc = cosines(S, X)
    print(f"[{tag}] it {it}: frac {frac} |c|rel {np.linalg.norm(c):.3e} sigma {sigma(S, X):.4f} cos/sin {np.round(cc, 3)} "
          f"rank {r} sv tail {s[r - 2]:.1e},{s[r - 1]:.1e} max|X_l| {np.abs(X[S.collev == L]).max():.1e} [{time.time() - t0:.0f}s]",
          flush=True)
    np.save(f"swarm/M16/runs/{tag}_gn_L{L}.npy", X)
