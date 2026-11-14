"""M7: least-squares solve of the periodic (W) closed-line tower (per_tower.py) at Fourier resolution M.
usage: per_solve.py N M planar(0/1) seed [start.npz] [maxfev]
Prints the floor (residual norm) and its split by groups; saves swarm/M7/sol_N{N}_M{M}_p{planar}_s{seed}.npz.
A start file from another M is mapped by Fourier padding/truncation of the function blocks.
"""
import sys, time, os
import numpy as np
import jax
import jax.numpy as jnp
from scipy.optimize import least_squares
from per_tower import PerTower

N, M, planar, seed = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3] == '1', int(sys.argv[4])
start = sys.argv[5] if len(sys.argv) > 5 and sys.argv[5] != '-' else None
maxfev = int(sys.argv[6]) if len(sys.argv) > 6 else 400
tag = os.environ.get('M7_TAG', '')
tw = PerTower(N, M, planar=planar)
pfix = ~tw.free.copy()
if os.environ.get('M7_GAL', '1') == '1':
    tw.Mr = int(os.environ.get('M7_MR', str(M)))
LREG = float(os.environ.get('M7_REG', '1e-8'))
wreg = np.ones(tw.nfull)
for nm, sz in tw.lay:
    if sz >= 2 * M:
        kk = np.concatenate([[0], np.repeat(np.arange(1, M + 1), 2)]) if sz == 2 * M + 1 else np.repeat(np.arange(1, M + 1), 2)
        wreg[tw.sl[nm]] = (1.0 + kk) ** 2
for nm in [a for a in os.environ.get('M7_FIX', 'j1,s1').split(',') if a]:
    tw.free[tw.sl[nm]] = False
tw.ifree = np.where(tw.free)[0]; tw.nx = len(tw.ifree)
rng = np.random.default_rng(seed)
xf = np.zeros(tw.nfull)
for nm, sl in tw.lay:
    s_ = tw.sl[nm]; L = s_.stop - s_.start
    dec = np.repeat(0.5 ** np.arange(1, M + 2), 2)[:L] if L >= 2 * M else np.ones(L)
    if L == 2 * M + 1:
        dec = np.concatenate([[1.0], dec[:2 * M]])
    xf[s_] = rng.normal(size=L) * float(os.environ.get('M7_AMP', '0.05')) * dec
xf[tw.sl['s1']] = float(os.environ.get('M7_S1', '0.3'))
xf[tw.sl['j1']] = 1.0
xf[tw.sl['tau'].start] = float(os.environ.get('M7_TAU', '0.3'))
if start:
    d = np.load(start, allow_pickle=True)
    lay0, x0f = list(d['lay']), d['xf']
    off = 0
    for nm, sz in lay0:
        nm = str(nm); sz = int(sz)
        if nm in tw.sl:
            s_ = tw.sl[nm]; L = s_.stop - s_.start
            v = x0f[off:off + sz]
            m_ = min(L, sz)
            xf[s_] = 0.0
            xf[s_.start:s_.start + m_] = v[:m_]
        off += sz
if planar:
    xf[pfix] = 0.0
xfix = jnp.array(xf)
def resid(x):
    return jnp.concatenate([tw.residual(x, xfix), LREG * jnp.array(wreg[tw.ifree]) * x])


f = jax.jit(resid)
CH = int(os.environ.get("M7_CH", "16"))
jv = jax.vmap(lambda x, v: jax.jvp(resid, (x,), (v,))[1], in_axes=(None, 0))
if os.environ.get('M7_JIT', '0') == '1':
    jv = jax.jit(jv)


def jac(x):
    x = jnp.array(x)
    n = x.shape[0]
    cols = []
    for i in range(0, n, CH):
        V = np.zeros((CH, n)); m = min(CH, n - i)
        V[np.arange(m), i + np.arange(m)] = 1.0
        cols.append(np.array(jv(x, jnp.array(V)))[:m])
    return np.concatenate(cols, 0).T


x0 = xf[tw.ifree]
t0 = time.time()
r0 = np.array(f(jnp.array(x0)))
print(f'N={N} M={M} planar={planar} seed={seed} nx={tw.nx} nres={r0.size} |r0|={np.linalg.norm(r0):.3e}', flush=True)
sol = least_squares(lambda x: np.array(f(jnp.array(x))), x0, jac=jac, method=os.environ.get('M7_METH', 'lm'),
                    x_scale=('jac' if os.environ.get('M7_XS', '0') == '1' else 1.0),
                    max_nfev=maxfev, ftol=1e-15, xtol=1e-15, gtol=1e-15)
x = sol.x
r, groups, B = tw.residual(jnp.array(x), xfix, parts=True)
r = np.array(r)
print(f'  nfev={sol.nfev} time={time.time() - t0:.0f}s |r|={np.linalg.norm(r):.3e} (with reg {np.linalg.norm(sol.fun):.3e}) status={sol.status}', flush=True)
off = 0
parts = []
for g, L in groups:
    parts.append(f'{g}:{np.linalg.norm(r[off:off + L]):.1e}'); off += L
print('  ' + ' '.join(parts))
xs = np.array(tw.full(jnp.array(x), xfix))
nu = np.array(B['nu'].c); sig = np.array(B['sig'].c)
print(f'  s1={xs[tw.sl["s1"]][0]:.3f} j1={xs[tw.sl["j1"]][0]:.3f} nu in [{nu.min():.3f},{nu.max():.3f}] '
      f'sig in [{sig.min():.3f},{sig.max():.3f}] |x|={np.linalg.norm(x):.2f}')
J = jac(x)
sv = np.linalg.svd(J, compute_uv=False)
print(f'  sv: max {sv[0]:.2e}, min {sv[-1]:.2e}, #sv<1e-8*max {int(np.sum(sv < 1e-8 * sv[0]))}')
np.savez(f'swarm/M7/sol{tag}_N{N}_M{M}_p{int(planar)}_s{seed}.npz', xf=xs, lay=np.array(tw.lay, dtype=object),
         res=np.linalg.norm(r))
