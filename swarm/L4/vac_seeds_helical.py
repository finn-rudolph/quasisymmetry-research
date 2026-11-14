"""P1's Theorem-A rank criterion at RATIONAL helically symmetric VACUUM seeds: P1's seed_helical.py with p' = 0
(helical Grad-Shafranov with constant Ch and no pressure: curl B = 0).  Parameters as P1's H1-H4 with P1 -> 0.
usage: vac_seeds_helical.py Nmax"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'P1'))
import numpy as np
from serp import P
from seed_helical import helical_seed
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "L3")); from turning import report
from rigid_rank import load_lin

Nmax = int(sys.argv[1])
lin_fun, keys = load_lin()
seeds = {'HV1': ('3/5', '7/5', '0', 2, '1/3', '9/10', '4/7', '1', '1/2'),
         'HV2': ('-4/3', '5/6', '0', 3, '1/5', '6/5', '-3/8', '2/3', '-1/4'),
         'HV3 (generic phase)': ('3/5', '7/5', '0', 2, '1/3', '9/10', '4/7', '1', '1/2', '1/3', '-2/5')}
for nm, par in seeds.items():
    bg = None
    for sgn in (1, -1):
        try:
            bg = helical_seed(Nmax + 4, *par, sgn=sgn, verbose=False); break
        except AssertionError as e:
            print(nm, 'sign', sgn, 'rejected:', e)
    if bg is None:
        continue
    low = [int(i + j) for i, j in np.argwhere(bg['P'].a % P)]
    print(f"{nm} (k, Ch, p', m, delta, r0, a1, h0, h1, ...) = {par}: p' series zero below degree "
          f"{min(low) if low else 'inf'}; C' zero below degree "
          f"{min([int(i + j) for i, j in np.argwhere(bg['C_p'].a % P)] or [99])}", flush=True)
    report(bg, Nmax, lin_fun, keys, Nmin=5)
