"""Validation of nae.py against the Garren-Boozer first-order result (pyQSC 'r1 section 5.1'):
axis R = 1 + 0.045 cos 3phi, z = -0.045 sin 3phi, etabar = -0.9, I2 = 0  ->  iota0 = 0.418306910215178."""
import sys, numpy as np
from nae import NAE, initial_guess
nf = int(sys.argv[1]) if len(sys.argv) > 1 else 12
prob = NAE(2, nf, qs=False, fix_axis=True, fix={('B', 0): 0, 'I': 0, 'pp': 0})
p0 = initial_guess(prob, [1, 0.045], [0, -0.045], 3, etabar=-0.9)
p, res, sol = prob.solve(p0, max_nfev=100)
print("nf", nf, "residual", res, "iota0", float(p['iota'][0]), "target 0.418306910215178", "nfev", sol.nfev)
g = prob.axis_geometry(p)
print("axis: speed_var %.2e kappa_var %.3f tau_max %.3f" % (g['speed_var'], g['kappa_var'], g['tau_max']))
