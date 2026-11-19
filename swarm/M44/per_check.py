"""M7: consistency check of per_tower.py at a random point: (a) E^(n)_k = a_k + b_k cos th (pointwise
correction of Div), (b) g_thz^(n) non-mean th-independent, (c) Jac^(n) = j_n delta_k0, (e) Q^(m) = 0 up to the
same Div correction, top-harmonic identities."""
import sys
import numpy as np
import jax.numpy as jnp
from per_tower import PerTower, zharm, dot

N = int(sys.argv[1]); M = int(sys.argv[2]); planar = len(sys.argv) > 3 and sys.argv[3] == 'planar'
tw = PerTower(N, M, planar=planar)
rng = np.random.default_rng(3)
xf = np.zeros(tw.nfull)
for nm, sl in tw.sl.items():
    L = sl.stop - sl.start
    dec = np.repeat(0.5 ** np.arange(1, M + 2), 2)[:L] if L >= 2 * M else np.ones(L)
    xf[sl] = rng.normal(size=L) * 0.4 * dec
xf[tw.sl['s1']] = 0.5
if planar:
    xf[~tw.free] = 0.0
r, groups, B = tw.residual(jnp.array(xf[tw.ifree]), jnp.array(xf), parts=True)
print('groups', groups, 'nx', tw.nx, 'nres', r.shape[0])
X, Xt, Xz = B['X'], B['Xt'], B['Xz']
pts = dict(tw.pts)
for n in range(1, N + 1):
    E = sum((dot(Xt[a], Xt[n - a]) for a in range(1, n)), dot(Xt[0], Xt[n]) * 2.0)
    hs = zharm(n, kmin=1)
    Ek = tw.proj(E, hs).c
    if n >= 2:
        F = pts[f'a{n}'].reshape(2, len(hs))
        corr = 0.5 * (F[0] + F[1])[:, None] + 0.5 * (F[0] - F[1])[:, None] * tw.costh
        # E_k = a_k + b_k cos th times the Div prefactor inverse: Pv = (-sig/2nu) * ... so E = (a+b cos)/(-sig/2nu)
        corr = corr / ((B['sig'] / B['nu']).c * (-0.5))
        print(f'(a){n}: max|E_k - corr| = {float(jnp.max(jnp.abs(Ek - corr))):.1e}  (|E_k| {float(jnp.max(jnp.abs(Ek))):.1e})')
    else:
        print(f'(a){n}: max|E_k| = {float(jnp.max(jnp.abs(Ek))):.1e}')
    G = sum((dot(Xt[a], Xz[n - a]) for a in range(1, n)), dot(Xt[0], Xz[n]))
    Gk = tw.proj(G, hs).c
    print(f'(b){n}: th-variation of g_thz non-mean = {float(jnp.max(jnp.abs(Gk - Gk.mean(-1, keepdims=True)))):.1e}')
    J = tw.jac(n, X, Xt, Xz) if n >= 2 else None
    if n >= 2:
        cod = zharm(n + 1, kmax=n + 1)
        Jc = tw.proj(J, cod).c
        jn = float(xf[tw.sl[f'j{n}']][0]) if n % 2 == 1 else 0.0
        Jc = Jc.at[0].add(-jn) if n % 2 == 1 else Jc
        print(f'(c){n}: max|Jac^(n) - j_n delta| = {float(jnp.max(jnp.abs(Jc))):.1e}')
for k, v in B['info'].items():
    print('identity', k, float(jnp.max(jnp.abs(v.c))))
for n in range(2, N + 2):
    P = tw.proj(tw.phi(n, X, Xt, Xz), [(n, 'c'), (n, 's')]).c
    print(f'top harmonic Phi_{n}: {float(jnp.max(jnp.abs(P))):.1e}')
