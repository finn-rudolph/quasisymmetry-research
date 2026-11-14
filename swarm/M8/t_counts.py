"""Counts of the V(B) jet system at seeds (M8): kernel dims, projections on K-jets, strain projection, rank O_2.
usage: t_counts.py Lmax kind [kind...]   kind in A, C, D, B, raxi, rand
"""
import sys
import time
import numpy as np
from zj import build, Layout, proj_dims, rank, strain_rows, split_strain, P
from seeds import solovev, random_axi, random_field

Lmax = int(sys.argv[1])
kinds = sys.argv[2:] or ['A']
rng = np.random.default_rng(1)
for kind in kinds:
    n = Lmax
    if kind in 'ABCD':
        B = solovev(n, kind)
    elif kind == 'raxi':
        B, _ = random_axi(n, rng)
    elif kind == 'rand':
        B = random_field(n, rng)
    B0 = [int(b.a[0, 0, 0]) for b in B]
    for L in range(4, Lmax + 1):
        t0 = time.time()
        M, lay = build(B, L)
        pdims, kd = proj_dims(M, lay)
        r = M.shape[1] - kd
        Sr = strain_rows(lay)
        kS = M.shape[1] - rank(np.vstack([M, Sr]))
        A2, As, _ = split_strain(M, lay, B0)
        rO = rank(np.hstack([A2, As])) - rank(A2)
        print(f'{kind} L={L}: {M.shape[0]}x{M.shape[1]} rank {r} ker {kd}; proj K-jets {pdims}; '
              f'strain proj dim {kd - kS}; rank O_2 {rO}  ({time.time() - t0:.1f}s)', flush=True)
