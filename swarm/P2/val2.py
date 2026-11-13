"""Validation: first-order Garren-Boozer iota0 for a fixed axis (pyQSC r1 section 5.1 and 5.2), by continuation
P_1 -> P_2 with B_2 allowed to depend on phi (qs=False) and the axis fixed."""
import sys, numpy as np, jax.numpy as jnp
from nae import NAE, initial_guess, gn_solve, pad
case = sys.argv[1]; nf = int(sys.argv[2])
if case == 'qa':
    rc, zs, nfp, eta, target = [1, 0.045], [0, -0.045], 3, -0.9, 0.418306910215178
else:
    rc, zs, nfp, eta, target = [1, 0.265], [0, -0.21], 4, -2.25, 1.93109725535729
pr1 = NAE(1, nf, qs=False, fix_axis=True, fix={('B', 0): 0, 'I': 0, 'pp': 0, 'iota': 0}, nfp=nfp)
p1, r1, h1 = gn_solve(pr1, initial_guess(pr1, rc, zs, etabar=eta))
pr2 = NAE(2, nf, qs=False, fix_axis=True, fix={('B', 0): 0, 'I': 0, 'pp': 0}, nfp=nfp)
p2, r2, h2 = gn_solve(pr2, pad(p1, pr2), verbose=False)
print(case, "nf", nf, "P1 res %.2e (%d its)  P2 res %.2e (%d its)  iota_N %.12f  target iota %.12f" % (r1, len(h1), r2, len(h2), float(p2['iota'][0]), target))
