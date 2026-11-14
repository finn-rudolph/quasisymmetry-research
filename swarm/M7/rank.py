"""M7: Jacobian rank of the local tower vs Taylor degree K at random points (linear function count, local in th).
usage: rank.py N planar(0/1) K1,K2,...   -> per K: unknowns, rows, rank, null dim, gap
"""
import sys
import numpy as np
import jax
import jax.numpy as jnp
from tpsa_tower import Tower

N = int(sys.argv[1]); planar = sys.argv[2] in ('1', 'p1', '1i'); infl = 'i' in sys.argv[2]
if infl:
    from tpsa_infl import InflTower as Tower
Ks = [int(a) for a in sys.argv[3].split(',')]
seed = int(sys.argv[4]) if len(sys.argv) > 4 else 1


def rand_point(tw, seed):
    rng = np.random.default_rng(seed)
    xf = np.zeros(tw.nfull)
    for nm, sl in tw.sl.items():
        L = sl.stop - sl.start
        xf[sl] = rng.normal(size=L) * (0.5 ** np.arange(L) * 0.7 if L == tw.K1 else 0.5)
    xf[tw.sl['sig'].start + 1] = 0.8
    xf[tw.sl['kap'].start] = 1.1
    xf[tw.sl['j1'].start] = 0.9
    if planar:
        xf[~tw.free] = 0.0
    xf[tw.sl['sig'].start] = 1.0
    if infl:
        xf[tw.sl['sig'].start + 1] = 0.0
        xf[tw.sl['sig'].start + 2] = 0.7
    return xf


def jacobian(f, x0, chunk=32):
    jv = jax.vmap(lambda v: jax.jvp(f, (x0,), (v,))[1])
    n = x0.shape[0]
    cols = []
    for i in range(0, n, chunk):
        V = np.zeros((chunk, n)); m = min(chunk, n - i)
        V[np.arange(m), i + np.arange(m)] = 1.0
        cols.append(np.array(jv(jnp.array(V)))[:m])
    return np.concatenate(cols, 0).T


prev = None
for K in Ks:
    tw = Tower(N, K, planar=planar)
    xf = rand_point(tw, seed)
    x0 = jnp.array(xf[tw.ifree])
    xfj = jnp.array(xf)
    f = lambda x: tw.residual(x, xfj)
    r, groups, _ = tw.residual(x0, xfj, parts=True)
    J = jacobian(f, x0)
    # equilibrate
    cn = np.linalg.norm(J, axis=0); cn[cn == 0] = 1
    Js = J / cn
    rn = np.linalg.norm(Js, axis=1); rn[rn == 0] = 1
    Js = Js / rn[:, None]
    sv = np.linalg.svd(Js, compute_uv=False)
    ratios = sv[:-1] / np.maximum(sv[1:], 1e-300)
    # rank = position of the largest gap among sv above 1e-14
    cand = np.where(sv[1:] < 1e-6 * sv[0])[0]
    rk = int(cand[0] + 1) if len(cand) else len(sv)
    gap = sv[rk - 1] / sv[rk] if rk < len(sv) else np.inf
    nx, nr = J.shape[1], J.shape[0]
    zc = int(np.sum(np.linalg.norm(J, axis=0) == 0))
    line = (f'K={K:3d} nx={nx:4d} rows={nr:4d} rank={rk:4d} null={nx - rk:4d} (zero cols {zc:3d}) '
            f'rowdef={nr - rk:4d} sv[rk-1]={sv[rk - 1]:.1e} sv[rk]={sv[rk] if rk < len(sv) else 0:.1e} '
            f'groups={[(g[0], g[1]) for g in groups]}')
    print(line, flush=True)
    if len(sys.argv) > 5:
        ls = np.log10(sv + 1e-300)
        print('  log10 sv (every 4th):', ' '.join(f'{v:.1f}' for v in ls[::4]))
        print('  largest log-gaps (pos, size):', [(int(i + 1), round(float(ls[i] - ls[i + 1]), 1)) for i in np.argsort(-(ls[:-1] - ls[1:]))[:4]])
