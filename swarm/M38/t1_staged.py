"""M38 t1: staged solves to stage Ls from random starts; counts (nullity at each stage vs dim Z_n - 5); check of the
final jet with M36's JetSys.residual (all equations of levels <= Ls).
Usage: sw run M38 t1_staged.py [Ls] [nstart] [seed] [maxit] [vp 0/1]"""
import gen  # noqa: sets one BLAS thread before numpy is imported
import sys, time
import numpy as np
from gen import Gen
from solve import Solver

Ls = int(sys.argv[1]) if len(sys.argv) > 1 else 9
ns = int(sys.argv[2]) if len(sys.argv) > 2 else 6
seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
maxit = int(sys.argv[4]) if len(sys.argv) > 4 else 300
vp = int(sys.argv[5]) if len(sys.argv) > 5 else 1
G = Gen(max(Ls, 5)); sv = Solver(G)
rng = np.random.default_rng(seed)
dimZ = {4: 28, 5: 35, 6: 40, 7: 42, 8: 40, 9: 33, 10: 20}
for k in range(ns):
    t0 = time.time()
    p, f, log, ok = sv.staged(rng, Ls, maxit=maxit, vp=vp)
    dt = time.time() - t0
    if not ok:
        print('start %d: FAILED %s (%.1f s)' % (k, log, dt)); continue
    pf = np.concatenate([p, np.zeros(Ls + 5)])
    X, q = G.build(pf, Lc=Ls, Lq=Ls)
    R = G.S.residual(G.to_jetsys(X))[G.rperm]
    rmax = np.abs(R[G.rlev <= Ls]).max()
    F, J, _ = sv.fun(p, Ls)
    s = np.linalg.svd(J, compute_uv=False)
    rank = int((s > 1e-8 * s[0]).sum())
    null = len(p) - rank + (Ls + 5)
    inv = G.invariants(X)
    print('start %d: %s | %.1f s | max|R_M36| %.0e | rank %d/%d, null+top %d (dimZ-5 = %d), gap %.0e | a %.3f G0 %.3f W0 %.2g |Q| %.2f |p| %.0f'
          % (k, log, dt, rmax, rank, len(F), null, dimZ[Ls] - 5, s[rank - 1] / max(s[rank] if rank < len(s) else 0, 1e-300),
             inv['a'], inv['G0'], inv['W0'], abs(inv['Q']), np.abs(p).max()))
