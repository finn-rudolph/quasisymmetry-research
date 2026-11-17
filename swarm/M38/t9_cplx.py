"""M38 t9: complex engine check (derivatives, holomorphy) and a few complex VP-LM runs.  Usage: sw run M38 t9_cplx.py [n] [seed]"""
import gen  # noqa: sets one BLAS thread before numpy is imported
import sys, time
import numpy as np
from gen import Gen
from solve import Solver
from vp import VP
n = int(sys.argv[1]) if len(sys.argv) > 1 else 3
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
G = Gen(10, cplx=True); sv0 = Solver(G); sv = Solver(G, inv=(0.75, 0.25)); v = VP(sv, 10)
rng = np.random.default_rng(seed)
p = np.concatenate([sv0.random_p2(rng, 1.0, 0.5)] + [sv0.rand_c(rng, m, 0.5) for m in range(3, 10)])
G.set_chart(complex(p[0]))
F, J, X = sv.fun(p, 10)
err = 0
for j in [0, 1, 3, 5, 6, 9, 20, 40, 60, 83]:
    for h in (1e-6, 1e-6j):
        pp = p.copy(); pp[j] += h; pm = p.copy(); pm[j] -= h
        d = (sv.fun(pp, 10, jac=False)[0] - sv.fun(pm, 10, jac=False)[0]) / (2 * h)
        err = max(err, np.abs(d - J[:, j]).max() / np.abs(J).max())
print('complex engine: FD check of the Jacobian in real and imaginary directions (holomorphy): %.1e; cond of chart: %.0e'
      % (err, max(G.chart_cond(p[0]))))
for k in range(n):
    p2 = sv0.random_p2(rng, 1.0, 0.5)
    p = np.concatenate([p2] + [sv0.rand_c(rng, m, 0.5) for m in range(3, 6)] + [np.zeros(50, dtype=complex)])
    G.set_chart(None); X, _ = G.build(p); G.set_chart(complex(p[0])); p = G.params_of(X, 9)
    t0 = time.time()
    r = v.lm(p[:v.nlow], p[v.nlow:], maxit=800, stall=80, stall_tol=1e-3, gtol=1e-6)
    X, _ = G.build(r['p']); inv = G.invariants(X)
    quad = (inv['a'] ** 2 + 2) ** 2 * inv['s'] ** 2 + 4 * (inv['a'] ** 2 + 1) * inv['t'] ** 2
    print('start %d: %s it %d f %.2e grel %.0e (%.0f s) | a %.3f%+.3fi G0 %.3f%+.3fi W0 %.3g%+.3gi |H| %.2f |quadric| %.2e |p| %.0f'
          % (k, r['status'], r['it'], r['f'], r['grel'], time.time() - t0, inv['a'].real, inv['a'].imag, inv['G0'].real, inv['G0'].imag,
             inv['W0'].real, inv['W0'].imag, inv['hnorm'], abs(quad), np.abs(r['p']).max()), flush=True)
