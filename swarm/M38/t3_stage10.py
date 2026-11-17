"""M38 t3: first look at stage 10: from random stage-9 jets (staged), least-squares c_9, then plain LM on q_4..q_10.
Usage: sw run M38 t3_stage10.py [nstart] [seed] [maxit]"""
import gen  # noqa: sets one BLAS thread before numpy is imported
import sys, time
import numpy as np
from gen import Gen
from solve import Solver

ns = int(sys.argv[1]) if len(sys.argv) > 1 else 8
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
maxit = int(sys.argv[3]) if len(sys.argv) > 3 else 600
wmin = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0
G = Gen(10); sv = Solver(G)
svw = (Solver(G, walls=dict(w=wmin, g=wmin, h=6.0)) if wmin > 0 else Solver(G, inv=(1 / 3, 1 / 3))) if wmin else sv
rng = np.random.default_rng(seed)


def desc(X, p):
    inv = G.invariants(X)
    return 'a %.3f G0 %+.3f W0 %+.3g |Q| %.2f |H| %.2f |p| %.0f' % (inv['a'], inv['G0'], inv['W0'], abs(inv['Q']), inv['hnorm'], np.abs(p).max())


k = 0
while k < ns:
    p, f, log, ok = sv.staged(rng, 9, maxit=500, vp=0)
    if not ok:
        continue
    k += 1
    p10 = sv.append_level(p, 9, rcond=1e-7)
    F, J, X = sv.fun(p10, 10)
    m = G.C[10].shape[0]
    d0 = np.linalg.norm(F[-m:]); f0 = np.linalg.norm(F)
    s = np.linalg.svd(J, compute_uv=False)
    print('start %d: stage 9 ok: %s | defect10 (LS in c_9) %.2e | sv(J): %.1e .. %.1e %.1e | %.1e %.1e %.1e %.1e %.1e'
          % (k, desc(X, p10), d0, s[0], s[77], s[78], *s[79:84]))
    t0 = time.time()
    r = svw.lm(p10, 10, maxit=maxit, stall=100, stall_tol=1e-3)
    print('      LM: %s it %d f~ %.2e f %.2e (%.1f s) | %s' % (r['status'], r['it'], r['f'], np.linalg.norm(sv.fun(r['p'], 10, jac=False)[0]), time.time() - t0, desc(r['X'], r['p'])))
