"""M38 t11: check of the umbilic rows (finite differences) and one restricted run."""
import gen  # noqa
import numpy as np
from gen import Gen
from solve import Solver
from vp import VP
G = Gen(10); sv = Solver(G, inv=(0.75, 0.25), sig=0.1, amax=4.0, umb=100.0)
rng = np.random.default_rng(7)
p = rng.normal(size=G.npar(9)) * 0.4; p[0] = 0.8
F, J, X = sv.fun(p, 10)
err = 0
for j in list(range(7)) + [10, 40, 80]:
    h = 1e-6
    pp = p.copy(); pp[j] += h; pm = p.copy(); pm[j] -= h
    d = (sv.fun(pp, 10, jac=False)[0] - sv.fun(pm, 10, jac=False)[0]) / (2 * h)
    err = max(err, np.abs(d - J[:, j]).max() / np.abs(J).max())
print('FD check with umbilic rows: %.1e (%d rows)' % (err, len(F)))
v = VP(sv, 10)
sv0 = Solver(G)
p2 = sv0.random_p2(rng, 1.0, 0.7); p2[1] = p2[0] * p2[3] / 2; p2[2] = 0
p = np.concatenate([p2] + [sv0.rand_c(rng, m, 0.5) for m in range(3, 6)] + [np.zeros(50)])
r = v.lm(p[:v.nlow], p[v.nlow:], maxit=800, stall=80, stall_tol=1e-3, gtol=1e-6)
X, _ = G.build(r['p']); inv = G.invariants(X)
print('umbilic run: %s it %d f %.2e | a %.3f G0 %+.3f W0 %+.3g |H| %.2f |Q| %.1e' % (r['status'], r['it'], r['f'], inv['a'], inv['G0'], inv['W0'], inv['hnorm'], abs(inv['Q'])))
