"""Coefficient growth along a path: max |coefficient| by degree in rho = 1 units and the growth rate
(c_hi/c_lo)^(1/(hi-lo)) between degrees 4 and 10 (~ 1/radius of convergence).  usage: radius.py N,rho,free,file ..."""
import sys, numpy as np
from m15lib import mk, load_vec, rescale, coef_by_deg
for spec in sys.argv[1:]:
    N0, r0, fr, f = spec.split(',')
    So = mk(int(N0), float(r0), free=fr == '1')
    S1 = mk(10, 1.0, free=True)
    y = rescale(So, load_vec(f), S1)
    c = coef_by_deg(S1, y)
    rate = (c[9] / c[3]) ** (1 / 6)
    print(f"{f.split('/')[-1]:22s} max coef deg 1..10 (rho=1): " + " ".join(f"{x:.1e}" for x in c[:10]) + f" | growth {rate:.2f}", flush=True)
