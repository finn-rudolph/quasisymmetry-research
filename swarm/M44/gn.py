"""M44: Levenberg-Marquardt with dense Jacobian + SVD on M7's uneliminated periodic tower (unel.py).

usage: gn.py N M planar(0/1) start.npz out.npz [iters]
env:   M44_FIX  comma list of names kept fixed (default 'j1,s1'; '' frees both)
       M44_NTH  number of th points (default 4M+8)
       M44_NOPHI=1 drop the Phi_{N+1} rows (planted control: count +1 system)
       M44_SV=1 print the singular spectrum summary at the end
Start files are M7 'U' checkpoints (xf, lay); blocks are padded / truncated in Fourier.
Prints per iteration |r| (weight 1/sqrt(Nth) as in M7), the LM parameter, the step norm, the predicted and actual
decrease; at the end the split by equation group, tails of every Fourier block, and the constants.
"""
import sys, os, time
import numpy as np
import jax
import jax.numpy as jnp
from unel import UnelTower

jax.config.update("jax_enable_x64", True)


def remap(lay0, x0f, sl_new, nfull):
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


def setup(N, M, planar, start, fix, Nth=None, nophi=False):
    tw = UnelTower(N, M, Nth=Nth, planar=planar)
    pfix = ~tw.free.copy()
    d = np.load(start, allow_pickle=True)
    xf = remap(list(d['lay']), d['xf'], tw.sl, tw.nfull)
    for nm in fix:
        tw.free[tw.sl[nm]] = False
    tw.ifree = np.where(tw.free)[0]; tw.nx = len(tw.ifree)
    if planar:
        xf[pfix] = 0.0
    xfix = jnp.array(xf)
    r0, groups, _ = tw.residual(jnp.array(xf[tw.ifree]), xfix, parts=True)
    keep = np.ones(int(r0.shape[0]), bool)
    if nophi:
        off = 0
        for g, L in groups:
            if g.startswith('phi'):
                keep[off:off + L] = False
            off += L
    ikeep = jnp.array(np.where(keep)[0])
    groups2 = [(g, L) for g, L in groups if not (nophi and g.startswith('phi'))]

    def res(x):
        return tw.residual(x, xfix)[ikeep]
    f = jax.jit(res)
    CH = int(os.environ.get('M44_CH', '128'))
    jv = jax.jit(jax.vmap(lambda x, v: jax.jvp(res, (x,), (v,))[1], in_axes=(None, 0)))

    def jac(x):
        x = jnp.array(x)
        n = x.shape[0]
        cols = []
        for i in range(0, n, CH):
            V = np.zeros((CH, n)); m = min(CH, n - i)
            V[np.arange(m), i + np.arange(m)] = 1.0
            cols.append(np.array(jv(x, jnp.array(V)))[:m])
        return np.concatenate(cols, 0).T
    return tw, xf, xfix, f, jac, groups2


def split(r, groups):
    off = 0; out = {}
    for g, L in groups:
        out[g] = float(np.linalg.norm(r[off:off + L])); off += L
    return out


def lm(f, jac, x0, iters, mu0=1e-3, log=print, save=None):
    x = x0.copy()
    r = np.array(f(jnp.array(x))); nr = np.linalg.norm(r)
    mu = mu0
    t0 = time.time()
    J = None
    for it in range(iters):
        if J is None:
            J = jac(x)
            U, s, Vt = np.linalg.svd(J, full_matrices=False)
            g = U.T @ r
        ok = False
        for _ in range(12):
            lam = mu * s[0] ** 2
            dx = -Vt.T @ (s * g / (s * s + lam))
            xn = x + dx
            rn = np.array(f(jnp.array(xn))); nrn = np.linalg.norm(rn)
            pred = nr ** 2 - np.linalg.norm(r + J @ dx) ** 2
            act = nr ** 2 - nrn ** 2
            rho = act / pred if pred > 0 else -1.0
            if np.isfinite(nrn) and rho > 1e-3:
                ok = True
                break
            mu *= 8.0
        if not ok:
            log(f'  it {it}: no acceptable step (mu={mu:.1e}); stop')
            break
        log(f'  it {it:3d} |r|={nrn:.6e} mu={mu:.1e} |dx|={np.linalg.norm(dx):.2e} rho={rho:.2f} '
            f'cond={s[0] / s[-1]:.1e} t={time.time() - t0:.0f}s')
        rel = (nr - nrn) / nr
        x, r, nr = xn, rn, nrn
        J = None
        if rho > 0.75:
            mu = max(mu / 5.0, 1e-18)
        elif rho < 0.25:
            mu *= 3.0
        if save is not None:
            save(x, nr)
        if rel < 1e-9 and mu <= 1e-16:
            log('  converged (relative decrease < 1e-9 at mu ~ 0)')
            break
        if nr < 1e-13:
            break
    return x, r


if __name__ == '__main__':
    N, M, planar = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3] == '1'
    start, out = sys.argv[4], sys.argv[5]
    iters = int(sys.argv[6]) if len(sys.argv) > 6 else 30
    fix = [a for a in os.environ.get('M44_FIX', 'j1,s1').split(',') if a]
    Nth = int(os.environ['M44_NTH']) if 'M44_NTH' in os.environ else None
    nophi = os.environ.get('M44_NOPHI', '0') == '1'
    tw, xf, xfix, f, jac, groups = setup(N, M, planar, start, fix, Nth=Nth, nophi=nophi)
    x0 = xf[tw.ifree]
    r0 = np.array(f(jnp.array(x0)))
    print(f'N={N} M={M} Nth={tw.Nth} planar={planar} fix={fix} nophi={nophi} nx={tw.nx} nres={r0.size} '
          f'|r0|={np.linalg.norm(r0):.4e}', flush=True)

    def save(x, nr):
        np.savez(out, xf=np.array(tw.full(jnp.array(x), xfix)), lay=np.array(tw.lay, dtype=object), res=nr)

    def log(s):
        print(s, flush=True)
    x, r = lm(f, jac, x0, iters, mu0=float(os.environ.get('M44_MU', '1e-3')), log=log, save=save)
    sp = split(r, groups)
    print(f'  final |r|={np.linalg.norm(r):.6e}')
    print('  ' + ' '.join(f'{k}:{v:.1e}' for k, v in sp.items()))
    xs = np.array(tw.full(jnp.array(x), xfix))
    worst = (0.0, '')
    for nm, sz in tw.lay:
        if sz >= 2 * M:
            v = xs[tw.sl[nm]]
            nv = np.linalg.norm(v)
            if nv > 0:
                t = np.linalg.norm(v[-4:]) / nv
                if t > worst[0]:
                    worst = (t, nm)
    print(f'  worst relative last-2-mode tail {worst[0]:.2e} in block {worst[1]}')
    print('  constants: ' + ' '.join(f'{nm}={xs[tw.sl[nm]][0]:.10g}' for nm, sz in tw.lay if sz == 1))
    if os.environ.get('M44_SV', '0') == '1':
        J = jac(x)
        s = np.linalg.svd(J, compute_uv=False)
        print(f'  singular values: max {s[0]:.2e}; smallest 8: ' + ' '.join(f'{v:.2e}' for v in s[-8:]))
    save(x, np.linalg.norm(r))
