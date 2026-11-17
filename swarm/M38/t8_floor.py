"""M38 t8: anatomy of a valley-floor point: per-level residuals, singular values of the reduced Jacobian, invariants.
Usage: sw run M38 t8_floor.py [seed] [index of start] [maxit]"""
import gen  # noqa: sets one BLAS thread before numpy is imported
import sys, time
import numpy as np
from gen import Gen
from solve import Solver
from vp import VP
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 3
idx = int(sys.argv[2]) if len(sys.argv) > 2 else 9
maxit = int(sys.argv[3]) if len(sys.argv) > 3 else 600
G = Gen(10); sv0 = Solver(G); sv = Solver(G, inv=(0.5, 0.5))
v = VP(sv, 10)
rng = np.random.default_rng([seed, 0])
for k in range(idx + 1):
    p2 = sv0.random_p2(rng, 1.0, 0.7)
    p = np.concatenate([p2] + [sv0.rand_c(rng, m, 0.5) for m in range(3, 6)] + [np.zeros(50)])
r = v.lm(p[:v.nlow], p[v.nlow:], maxit=maxit, stall=80, stall_tol=1e-3, gtol=1e-7)
print('%s it %d f %.3e grel %.1e' % (r['status'], r['it'], r['f'], r['grel']))
h = r['hist']
print('history: ' + ' '.join('%d:%.2e' % (i, h[i]) for i in (0, 5, 10, 20, 40, 80, 160, 320, 600) if i < len(h)))
plow, c = r['plow'], r['c']
Fs, Jr, c1, aux = v.eval(plow, c)
lev = sv.levvec(10)
print('per-level |F^_n| (projected): ' + ' '.join('%d:%.1e' % (n, np.linalg.norm(Fs[lev == n])) for n in range(4, 11)))
s = np.linalg.svd(Jr, compute_uv=False)
print('sv of reduced Jacobian (34 cols): ' + ' '.join('%.1e' % x for x in s))
X, q = G.build(np.concatenate([plow, c1]))
inv = G.invariants(X)
print('invariants: a %.3f G0 %+.3f W0 %+.3g |H| %.2f |Q| %.2f om %+.2f theta %.2f | H11 %.2f H12 %.2f H13 %.2f H23 %.2f'
      % (inv['a'], inv['G0'], inv['W0'], inv['hnorm'], abs(inv['Q']), inv['om'], plow[5], inv['H11'], inv['H12'], inv['H13'], inv['H23']))
print('level profile max|X_n|: ' + ' '.join('%d:%.1e' % (n, np.abs(X[G.lev == n]).max()) for n in range(2, 10)))
np.save('swarm/M38/runs/floor_%d_%d.npy' % (seed, idx), np.concatenate([plow, c1]))
