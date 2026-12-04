"""X81 brief: which profile variations (mu_m, nu_m) occur in the linearized ED tangent space at a seed.
Prints the dimension of the projection of the solution space onto {mu_m, nu_m : m <= mmax} for several mmax,
and onto mu alone / nu alone."""
import sys, json
import numpy as np
from ser2 import S2
import ed_tangent as E

seed, p, K = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
S = S2(K + 8, p)
bg = E.background(S, seed)
if isinstance(bg.get('v0'), str):
    bg['v0'] = E.mode_from_kernel(S, bg, K + 1, K + 6)
M, kinds = E.build(S, bg, K, 'ed')
n = M.shape[1]
r = E.rank(M, p)
out = {}
for label, sel in [('mu+nu', ('mu', 'nu')), ('mu', ('mu',)), ('nu', ('nu',))]:
    for mmax in range(0, 6):
        lowset = [j for j, kd in enumerate(kinds) if kd[0] in sel and kd[1] <= mmax]
        hi = [j for j in range(n) if j not in set(lowset)]
        rh = E.rank(M[:, hi], p)
        out[f'{label}<= {mmax}'] = (n - r) - (len(hi) - rh)
print(json.dumps(dict(seed=seed, p=p, K=K, sol_dim=n - r, profile_projection=out)))
