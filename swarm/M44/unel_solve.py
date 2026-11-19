"""M7: least squares for the uneliminated periodic tower (unel.py).
usage: unel_solve.py N M planar(0/1) start maxfev [Nth]
start: eliminated solution (per_solve.py npz, any N <= this N, its M is padded/truncated) or unel npz ('U:' prefix).
Saves swarm/M7/u{tag}_N{N}_M{M}_p{planar}.npz.  Env: M7_FIX (default j1,s1), M7_TAG.
"""
import sys, os, time
import numpy as np
import jax
import jax.numpy as jnp
from scipy.optimize import least_squares
from per_tower import PerTower
from unel import UnelTower

N, M, planar = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3] == '1'
start, maxfev = sys.argv[4], int(sys.argv[5])
Nth = int(sys.argv[6]) if len(sys.argv) > 6 else None
tag = os.environ.get('M7_TAG', '')
tw = UnelTower(N, M, Nth=Nth, planar=planar)
pfix = ~tw.free.copy()


def remap(lay0, x0f, sl_new, nfull, M_new):
    """map a saved full vector by names; Fourier blocks padded/truncated (layout 0, cos1, sin1, ...)."""
    xf = np.zeros(nfull)
    off = 0
    for nm, sz in lay0:
        nm = str(nm); sz = int(sz)
        if nm in sl_new:
            s_ = sl_new[nm]; L = s_.stop - s_.start
            m_ = min(L, sz)
            xf[s_.start:s_.start + m_] = x0f[off:off + m_]
        off += sz
    return xf


if start.startswith('U:'):
    d = np.load(start[2:], allow_pickle=True)
    xf = remap(list(d['lay']), d['xf'], tw.sl, tw.nfull, M)
else:
    d = np.load(start, allow_pickle=True)
    pt = PerTower(N, M, Nth=tw.Nth, planar=planar)
    xel = remap(list(d['lay']), d['xf'], pt.sl, pt.nfull, M)
    Bel = pt.build(jnp.array(xel))
    xf = tw.from_elim(Bel, xel, pt.sl)
for nm in [a for a in os.environ.get('M7_FIX', 'j1,s1').split(',') if a]:
    tw.free[tw.sl[nm]] = False
tw.ifree = np.where(tw.free)[0]; tw.nx = len(tw.ifree)
if planar:
    xf[pfix] = 0.0
xfix = jnp.array(xf)
f = jax.jit(lambda x: tw.residual(x, xfix))
CH = int(os.environ.get('M7_CH', '64'))
jv = jax.jit(jax.vmap(lambda x, v: jax.jvp(lambda y: tw.residual(y, xfix), (x,), (v,))[1], in_axes=(None, 0)))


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
r0, groups, _ = tw.residual(jnp.array(x0), xfix, parts=True)
r0 = np.array(r0)


def split(r):
    off = 0; out = {}
    for g, L in groups:
        out[g] = np.linalg.norm(r[off:off + L]); off += L
    return out


print(f'N={N} M={M} Nth={tw.Nth} planar={planar} nx={tw.nx} nres={r0.size} |r0|={np.linalg.norm(r0):.3e}', flush=True)
print('  start: ' + ' '.join(f'{k}:{v:.1e}' for k, v in split(r0).items() if v > 1e-6), flush=True)
best = {'r': np.inf, 'x': x0, 't': time.time()}
outname = f'swarm/M7/u{tag}_N{N}_M{M}_p{int(planar)}.npz'


def fun(x):
    r = np.array(f(jnp.array(x)))
    nr = np.linalg.norm(r)
    if nr < best['r']:
        best['r'] = nr; best['x'] = x.copy()
    if time.time() - best['t'] > 120:
        best['t'] = time.time()
        print(f'  progress {time.time() - t0:.0f}s best |r|={best["r"]:.3e}', flush=True)
        np.savez(outname, xf=np.array(tw.full(jnp.array(best['x']), xfix)), lay=np.array(tw.lay, dtype=object), res=best['r'])
    return r


sol = least_squares(fun, x0, jac=jac, method=os.environ.get('M7_METH', 'lm'),
                    x_scale=1.0, max_nfev=maxfev, ftol=1e-15, xtol=1e-15, gtol=1e-15)
r = np.array(f(jnp.array(sol.x)))
sp = split(r)
print(f'  nfev={sol.nfev} time={time.time() - t0:.0f}s |r|={np.linalg.norm(r):.3e} status={sol.status}', flush=True)
print('  ' + ' '.join(f'{k}:{v:.1e}' for k, v in sp.items()), flush=True)
xs = np.array(tw.full(jnp.array(sol.x), xfix))
# smoothness: tail of Fourier coefficients of all function blocks
tails = []
for nm, sz in tw.lay:
    if sz == 2 * M + 1:
        v = xs[tw.sl[nm]]
        tails.append((np.linalg.norm(v[-4:]), np.linalg.norm(v)))
tl = max(t[0] for t in tails); nrm = max(t[1] for t in tails)
print(f'  largest block norm {nrm:.2e}, largest last-2-mode norm {tl:.2e}', flush=True)
np.savez(f'swarm/M7/u{tag}_N{N}_M{M}_p{int(planar)}.npz', xf=xs, lay=np.array(tw.lay, dtype=object), res=np.linalg.norm(r))
