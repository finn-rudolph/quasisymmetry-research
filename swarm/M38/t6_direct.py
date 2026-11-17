"""M38 t6: direct (unstaged) VP-LM starts: iterations, evaluations, time.  Usage: sw run M38 t6_direct.py [beta] [gamma] [n]"""
import gen  # noqa: sets one BLAS thread before numpy is imported
import sys, time
import numpy as np
from gen import Gen
from solve import Solver
from vp import VP
beta = float(sys.argv[1]) if len(sys.argv) > 1 else 0.0
gamma = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0
n = int(sys.argv[3]) if len(sys.argv) > 3 else 3
G = Gen(10); sv0 = Solver(G); sv = Solver(G, inv=(beta, gamma))
v = VP(sv, 10)
rng = np.random.default_rng([1, 0])
cnt = [0]
orig = v.eval
def ev(plow, c):
    cnt[0] += 1
    return orig(plow, c)
v.eval = ev
for k in range(n):
    p2 = sv0.random_p2(rng, 1.0, 0.7)
    p = np.concatenate([p2] + [sv0.rand_c(rng, m, 0.5) for m in range(3, 6)] + [np.zeros(50)])
    cnt[0] = 0; t0 = time.time()
    r = v.lm(p[:v.nlow], p[v.nlow:], maxit=300, stall=80, stall_tol=1e-3)
    h = r['hist']
    print('start %d: %s it %d evals %d time %.1f s; f: %.2e -> %.2e (it 20: %.1e, 100: %.1e) | a %.2f |plow| %.0f |c| %.1e'
          % (k, r['status'], r['it'], cnt[0], time.time() - t0, h[0], r['f'], h[min(20, len(h)-1)], h[min(100, len(h)-1)], r['p'][0], np.abs(r['plow']).max(), np.abs(r['c']).max()), flush=True)
