"""M38 t10: finite-difference check of the full objective Jacobian (normaliser + symmetric-limit wall)."""
import gen  # noqa
import numpy as np
from gen import Gen
from solve import Solver
G = Gen(10); sv = Solver(G, inv=(0.75, 0.25), sig=0.3, amax=1.0)
rng = np.random.default_rng(5)
p = rng.normal(size=G.npar(9)) * 0.4; p[0] = 0.8
F, J, X = sv.fun(p, 10)
err = 0
for j in list(range(7)) + [10, 20, 40, 80]:
    h = 1e-6
    pp = p.copy(); pp[j] += h; pm = p.copy(); pm[j] -= h
    d = (sv.fun(pp, 10, jac=False)[0] - sv.fun(pm, 10, jac=False)[0]) / (2 * h)
    err = max(err, np.abs(d - J[:, j]).max() / np.abs(J).max())
print('FD check of the objective Jacobian with walls: %.1e; wall factor %.3f' % (err, sv.sigwall(p)[0]))
