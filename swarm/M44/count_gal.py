"""M44: Galerkin bookkeeping of M7's eliminated periodic tower (per_tower.py): number of residual rows (Phi modes
1..M per harmonic, pointwise numerators at th = 0, pi, periodicity) against free unknowns, with j1, s1 free.
Rows that vanish identically (by parity) are detected at a random point (|row| < 1e-9) and not counted.
The numerical rank of the Jacobian at the random point is printed too (dependent rows are not conditions)."""
import sys
import numpy as np
import jax, jax.numpy as jnp
from per_tower import PerTower
planar = sys.argv[1] == '1'
for N in (3, 4, 5):
    for M in (6, 8, 10):
        tw = PerTower(N, M, planar=planar)
        tw.Mr = M
        rng = np.random.default_rng(1)
        xf = np.zeros(tw.nfull)
        xf[tw.ifree] = 0.02 * rng.normal(size=tw.nx)
        xf[tw.sl['s1']] = 0.3; xf[tw.sl['j1']] = 1.0
        xfj = jnp.array(xf)
        r, groups, _ = tw.residual(jnp.array(xf[tw.ifree]), xfj, parts=True)
        r = np.array(r)
        J = np.array(jax.jacfwd(lambda x: tw.residual(x, xfj))(jnp.array(xf[tw.ifree])))
        off = 0; nz = 0; det = []
        for g, L in groups:
            seg = np.abs(J[off:off + L]).max(axis=1); off += L
            k = int(np.sum(seg > 1e-9))
            nz += k; det.append(f'{g}:{k}/{L}')
        s = np.linalg.svd(J, compute_uv=False)
        rank = int(np.sum(s > 1e-9 * s[0]))
        print(f'planar={planar} N={N} M={M}: unknowns {tw.nx}, non-zero rows {nz}, rank {rank}, rows-unknowns {nz - tw.nx}, '
              f'null dim {tw.nx - rank}, s[rank-1]/s[0]={s[rank - 1] / s[0]:.1e}' + (f', next {s[rank] / s[0]:.1e}' if rank < len(s) else ''))
    print('   ', ' '.join(det))
