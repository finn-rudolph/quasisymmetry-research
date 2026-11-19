"""M44: singular spectrum of the Jacobian of M7's uneliminated periodic tower at a checkpoint.
usage: spec.py N M planar ckpt.npz [nshow]     env M44_FIX as in gn.py (default: nothing fixed)
Prints the smallest singular values, for each the gradient component g_i = u_i.r, the Gauss-Newton step length
g_i/s_i, and the blocks that carry the right singular vector."""
import sys, os
import numpy as np
import jax.numpy as jnp
from gn import setup

N, M, planar = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3] == '1'
ck = sys.argv[4]
nshow = int(sys.argv[5]) if len(sys.argv) > 5 else 24
fix = [a for a in os.environ.get('M44_FIX', '').split(',') if a]
tw, xf, xfix, f, jac, groups = setup(N, M, planar, ck, fix)
x = xf[tw.ifree]
r = np.array(f(jnp.array(x)))
J = jac(x)
U, s, Vt = np.linalg.svd(J, full_matrices=False)
g = U.T @ r
print(f'N={N} M={M} planar={planar} fix={fix} nx={tw.nx} nres={r.size} |r|={np.linalg.norm(r):.4e} |J^T r|={np.linalg.norm(J.T @ r):.2e}')
print('log10(s) histogram:', dict(zip(*np.unique(np.floor(np.log10(s)).astype(int), return_counts=True))))
names = []
for nm, sz in tw.lay:
    names += [nm] * sz
names = np.array(names)[tw.ifree]
kmode = []
for nm, sz in tw.lay:
    if sz == 2 * M + 1:
        kmode += [0] + list(np.repeat(np.arange(1, M + 1), 2))
    elif sz == 2 * M:
        kmode += list(np.repeat(np.arange(1, M + 1), 2))
    else:
        kmode += [0] * sz
kmode = np.array(kmode)[tw.ifree]
for i in range(len(s) - 1, len(s) - 1 - nshow, -1):
    v = Vt[i]
    w = {}
    for nm in np.unique(names):
        w[nm] = float(np.sum(v[names == nm] ** 2))
    top = sorted(w.items(), key=lambda t: -t[1])[:3]
    kbar = float(np.sum(kmode * v ** 2))
    print(f'  s={s[i]:.2e} g={g[i]:+.1e} gn_step={g[i] / s[i]:+.1e} mean mode {kbar:4.1f}  ' + ' '.join(f'{a}:{b:.2f}' for a, b in top))
