"""Exact toroidal B=e_phi/R control, then perturb iota and re-solve."""
import json
import numpy as np
import jax.numpy as jnp
from vacuum_tower import VacuumTower, save, metrics
from nae import gn_solve

for N in (3, 4, 5):
    pr = VacuumTower(N, 0, fix={('B', 0): 0}, fix_axis=True)
    p = pr.zeros()
    a = .9
    p['G'] = p['G'].at[0].set(1.)
    p['x'][0] = p['x'][0].at[0, 0, 0].set(1.)
    p['x'][1] = p['x'][1].at[0, 0, 0].set(a).at[1, 0, 2].set(-1/a)
    p['x'][2] = p['x'][2].at[2, 0, 2].set(-.5)
    for n in range(1, N+1):
        bc = np.linalg.lstsq(np.array(pr.T[n]), (-a*np.cos(pr.th))**n, rcond=None)[0]
        p['B'][n-1] = jnp.array(bc[:, None])
    exact = metrics(pr, p)
    assert exact['F'] < 1e-13
    p['iota'] = p['iota'].at[0].set(.3)
    q, res, hist = gn_solve(pr, p, maxit=40, tol=1e-13)
    print(json.dumps(dict(N=N, exact_F=exact['F'], solved_F=res,
                         iota=float(q['iota'][0]), iterations=len(hist)-1)), flush=True)
    assert res < 1e-12 and abs(float(q['iota'][0])) < 1e-12
    save('swarm/X8/runs/circle_N%d.pkl' % N, q, metrics(pr, q))
