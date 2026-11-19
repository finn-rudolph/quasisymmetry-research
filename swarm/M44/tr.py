"""M44: trust-region Gauss-Newton (exact SVD subproblem, radius on |dx|) on M7's uneliminated periodic tower.
Unlike LM damped relative to the largest singular value, this takes full Gauss-Newton steps along the flat
directions (singular values 1e-9..1e-5) as far as the radius allows.

usage: tr.py N M planar(0/1) start.npz out.npz [iters] [delta0]
env:   M44_FIX (default 'j1,s1'), M44_NTH, M44_NOPHI, M44_SMIN (drop singular values below SMIN*s[0]; default 1e-13)
"""
import sys, os, time
import numpy as np
import jax.numpy as jnp
from gn import setup, split


def tr_step(s, g, Vt, delta, smin):
    """min |r + J dx| s.t. |dx| <= delta; g = U^T r."""
    keep = s > smin * s[0]
    sk, gk = s[keep], g[keep]
    full = -gk / sk
    if np.linalg.norm(full) <= delta:
        return Vt[keep].T @ full, 0.0
    lo, hi = 0.0, (sk[0] * np.linalg.norm(gk) / delta)
    for _ in range(200):
        lam = 0.5 * (lo + hi)
        n = np.linalg.norm(sk * gk / (sk * sk + lam))
        if n > delta:
            lo = lam
        else:
            hi = lam
        if hi - lo < 1e-14 * hi:
            break
    lam = hi
    return Vt[keep].T @ (-(sk * gk) / (sk * sk + lam)), lam


def solve(f, jac, x0, iters, delta0, smin, log, save=None):
    x = x0.copy()
    r = np.array(f(jnp.array(x))); nr = np.linalg.norm(r)
    delta = delta0
    t0 = time.time()
    J = None
    stall = 0
    for it in range(iters):
        if J is None:
            J = jac(x)
            U, s, Vt = np.linalg.svd(J, full_matrices=False)
            g = U.T @ r
        dx, lam = tr_step(s, g, Vt, delta, smin)
        xn = x + dx
        rn = np.array(f(jnp.array(xn))); nrn = np.linalg.norm(rn)
        pred = nr ** 2 - np.linalg.norm(r + J @ dx) ** 2
        act = nr ** 2 - nrn ** 2
        rho = act / pred if pred > 0 else -1.0
        okk = np.isfinite(nrn) and act > 0
        log(f'  it {it:3d} |r|={nr:.6e} -> {nrn:.6e} delta={delta:.1e} lam={lam:.1e} |dx|={np.linalg.norm(dx):.2e} '
            f'rho={rho:.2f} {"ok" if okk else "rej"} t={time.time() - t0:.0f}s')
        if okk:
            rel = (nr - nrn) / nr
            x, r, nr = xn, rn, nrn
            J = None
            if save is not None:
                save(x, nr)
            if rho > 0.75 and lam > 0:
                delta *= 2.0
            elif rho < 0.25:
                delta *= 0.5
            stall = stall + 1 if rel < 1e-6 else 0
            if stall >= 3 or nr < 1e-13:
                log('  stop: three accepted steps with relative decrease < 1e-6' if stall >= 3 else '  stop: |r| < 1e-13')
                break
        else:
            delta *= 0.25
            if delta < 1e-12:
                log('  stop: radius < 1e-12')
                break
    return x, r


if __name__ == '__main__':
    N, M, planar = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3] == '1'
    start, out = sys.argv[4], sys.argv[5]
    iters = int(sys.argv[6]) if len(sys.argv) > 6 else 30
    delta0 = float(sys.argv[7]) if len(sys.argv) > 7 else 0.05
    fix = [a for a in os.environ.get('M44_FIX', 'j1,s1').split(',') if a]
    Nth = int(os.environ['M44_NTH']) if 'M44_NTH' in os.environ else None
    nophi = os.environ.get('M44_NOPHI', '0') == '1'
    smin = float(os.environ.get('M44_SMIN', '1e-13'))
    tw, xf, xfix, f, jac, groups = setup(N, M, planar, start, fix, Nth=Nth, nophi=nophi)
    x0 = xf[tw.ifree]
    r0 = np.array(f(jnp.array(x0)))
    print(f'N={N} M={M} Nth={tw.Nth} planar={planar} fix={fix} nophi={nophi} nx={tw.nx} nres={r0.size} '
          f'|r0|={np.linalg.norm(r0):.4e}', flush=True)

    def save(x, nr):
        np.savez(out, xf=np.array(tw.full(jnp.array(x), xfix)), lay=np.array(tw.lay, dtype=object), res=nr)

    def log(s):
        print(s, flush=True)
    x, r = solve(f, jac, x0, iters, delta0, smin, log, save)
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
    save(x, np.linalg.norm(r))
