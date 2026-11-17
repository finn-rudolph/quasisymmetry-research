"""M38 t13: check of the planted zero set (vp.plantA): F' vanishes on the plane, Jacobian by finite differences."""
import gen  # noqa
import numpy as np
from gen import Gen
from solve import Solver
from vp import VP
G = Gen(10); sv = Solver(G, inv=(0.75, 0.25), sig=0.1, amax=4.0); v = VP(sv, 10)
pst = np.load('swarm/M38/runs/plant_p.npy')
rng = np.random.default_rng(3)
sc = np.abs(pst[:v.nlow]) + np.median(np.abs(pst[:v.nlow]))
V, _ = np.linalg.qr(sc[:, None] * rng.normal(size=(v.nlow, 3)))
v.plantA = (pst[:v.nlow].copy(), V)
p = pst.copy(); p[:v.nlow] += V @ np.array([0.3, -0.2, 0.5]); p[v.nlow:] += rng.normal(size=50)
print('|F\'| on the planted plane (arbitrary linear coordinates): %.1e' % np.linalg.norm(v.fun(p, jac=False)[0]))
p = pst * (1 + 0.05 * rng.normal(size=len(pst)))
F, J, _ = v.fun(p)
err = 0
for j in [0, 1, 5, 9, 20, 33, 40, 80]:
    h = 1e-6 * max(1, abs(p[j]))
    pp = p.copy(); pp[j] += h; pm = p.copy(); pm[j] -= h
    d = (v.fun(pp, jac=False)[0] - v.fun(pm, jac=False)[0]) / (2 * h)
    err = max(err, np.abs(d - J[:, j]).max() / np.abs(J).max())
print('FD check of the planted Jacobian: %.1e; |F\'| off the plane: %.2e' % (err, np.linalg.norm(F)))
