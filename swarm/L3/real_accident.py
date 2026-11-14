"""Do sub-principal accidents occur at REAL symmetric (GS) jets?  For random real GS data, scan f0 (toroidal field)
and track s6 = 6th smallest singular value of the column-normalised top block Q_4; refine local minima.
usage: real_accident.py nfam [seed]
"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from scipy.optimize import minimize_scalar
from float_check import sv_top

nfam = int(sys.argv[1]); rng = np.random.default_rng(int(sys.argv[2]) if len(sys.argv) > 2 else 0)
for fam in range(nfam):
    R0 = rng.uniform(0.6, 1.6); Z0 = rng.uniform(-0.5, 0.5)
    fco = list(rng.normal(size=3)); fco[0] = np.sign(fco[0]) * (0.3 + abs(fco[0]))
    gco = list(rng.normal(size=3)); pco = list(rng.normal(size=2)); qco = list(rng.normal(size=2))
    def s6(f0):
        try:
            s, _ = sv_top((R0, Z0, fco, gco, pco, qco, f0))
            return s[5] / s[6]
        except Exception:
            return np.nan
    grid = np.concatenate([-np.geomspace(5, 0.05, 80), np.geomspace(0.05, 5, 80)])
    vals = np.array([s6(f) for f in grid])
    mins = []
    for i in range(1, len(grid) - 1):
        if vals[i] <= vals[i - 1] and vals[i] <= vals[i + 1] and grid[i - 1] * grid[i + 1] > 0:
            r = minimize_scalar(s6, bracket=(grid[i - 1], grid[i], grid[i + 1]), tol=1e-12)
            mins.append((round(r.x, 6), float(r.fun)))
    print(f'family {fam}: min s6/s7 on grid {np.nanmin(vals):.2e}; refined local minima (f0, s6/s7):',
          [(x, f'{v:.1e}') for x, v in mins], flush=True)
