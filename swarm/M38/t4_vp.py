"""M38 t4: VP-LM at stage 10 from random stage-9 jets, scale-invariant residuals.
Usage: sw run M38 t4_vp.py [nstart] [seed] [maxit] [beta] [gamma]"""
import gen  # noqa: sets one BLAS thread before numpy is imported
import sys, time
import numpy as np
from gen import Gen
from solve import Solver
from vp import VP

ns = int(sys.argv[1]) if len(sys.argv) > 1 else 6
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
maxit = int(sys.argv[3]) if len(sys.argv) > 3 else 400
beta = float(sys.argv[4]) if len(sys.argv) > 4 else 1 / 3
gamma = float(sys.argv[5]) if len(sys.argv) > 5 else 1 / 3
G = Gen(10); sv = Solver(G); svi = Solver(G, inv=(beta, gamma))
vp = VP(svi, 10)
rng = np.random.default_rng(seed)


def desc(p):
    X, q = G.build(p)
    inv = G.invariants(X)
    return 'a %.3f G0 %+.3f W0 %+.3g |Q| %.2f |H| %.2f |p| %.0f' % (inv['a'], inv['G0'], inv['W0'], abs(inv['Q']), inv['hnorm'], np.abs(p).max())


k = 0
while k < ns:
    p, f, log, ok = sv.staged(rng, 9, maxit=500, vp=0)
    if not ok:
        continue
    k += 1
    p10 = np.concatenate([p, np.zeros(14)])
    t0 = time.time()
    r = vp.lm(p10[:vp.nlow], p10[vp.nlow:], maxit=maxit, stall=60, stall_tol=1e-3)
    h = r['hist']
    print('start %d: %s\n   VP: %s it %d f^ %.2e -> %.2e (it 50: %.1e, 100: %.1e, 200: %.1e) (%.1f s) | %s'
          % (k, desc(p10), r['status'], r['it'], h[0], r['f'], h[min(50, len(h) - 1)], h[min(100, len(h) - 1)], h[min(200, len(h) - 1)],
             time.time() - t0, desc(r['p'])))
