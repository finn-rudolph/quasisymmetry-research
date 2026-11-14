"""Controls for surface_2d.py: (i) helical seeds H1-H4 (P1 seed_helical.py); (ii) only the three equations
pt, st, tt (without the two E_pp-free combinations of pp, ps, ss) -> expected NOT rigid.
usage: surface_2d_more.py helical N | surface_2d_more.py three seed N"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'P1'))
import numpy as np
from serp import P
from rigid_rank import load_lin, rref_mod_p, SEEDS
from seed import solovev_seed
from seed_helical import helical_seed
from surface_2d import surface_ops2, jet2

HS = {'H1': ('3/5', '7/5', '-11/10', 2, '1/3', '9/10', '4/7', '1', '1/2'),
      'H2': ('-4/3', '5/6', '2/3', 3, '1/5', '6/5', '-3/8', '2/3', '-1/4'),
      'H3': ('3/5', '7/5', '-11/10', 2, '1/3', '9/10', '4/7', '1', '1/2', '1/3', '-2/5'),
      'H4': ('-4/3', '5/6', '2/3', 3, '1/5', '6/5', '-3/8', '2/3', '-1/4', '-1/2', '3/7')}


def report(label, surf, N, n):
    M, cols = jet2(surf, N, n)
    deg = np.array([sum(c) for c in cols] * 4)
    order = np.argsort(-deg, kind='stable')
    r, piv, _ = rref_mod_p(M[:, order].copy())
    free = sorted(set(range(M.shape[1])) - set(piv))
    fd = deg[order][free]
    print(f'{label} N={N}: {M.shape[0]}x{M.shape[1]} rank {r}; proj deg<=K: {[int(np.sum(fd <= K)) for K in range(N + 1)]}',
          flush=True)


lin_fun, keys = load_lin()
mode = sys.argv[1]
if mode == 'helical':
    N = int(sys.argv[2]); n = N + 4
    for nm, par in HS.items():
        bg = None
        for sgn in (1, -1):
            try:
                bg = helical_seed(n + 2, *par, sgn=sgn, verbose=False)
                break
            except AssertionError:
                pass
        if bg is None:
            print(nm, 'seed failed'); continue
        surf, names, _ = surface_ops2(bg, lin_fun, keys, n)
        report('helical ' + nm, surf, N, n)
else:
    seed, N = sys.argv[2], int(sys.argv[3]); n = N + 4
    bg = solovev_seed(n + 2, *SEEDS[seed], verbose=False)
    surf, names, _ = surface_ops2(bg, lin_fun, keys, n)
    report('only pt,st,tt, seed ' + seed, surf[:3], N, n)
    report('pt,st,tt + one combo, seed ' + seed, surf[:4], N, n)
