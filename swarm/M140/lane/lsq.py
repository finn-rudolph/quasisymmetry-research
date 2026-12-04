"""Gauss-Newton (minimum-norm / least-squares steps) with rows scaled by gradient norms, forward differences,
step cap 1 and backtracking; for any batched residual function resfun(Z) -> (B, m), real or holomorphic."""
import numpy as np


def solve(resfun, z, iters=100, tol=1e-12, log=None):
    z = z.copy()
    B, n = z.shape
    ok = np.zeros(B, dtype=bool)
    resn = np.full(B, np.inf)
    active = np.ones(B, dtype=bool)
    for it in range(iters):
        idx = np.nonzero(active)[0]
        if len(idx) == 0:
            break
        h = 1e-7 * np.maximum(1.0, np.abs(z[idx]))
        Z = np.repeat(z[idx][:, None, :], n + 1, axis=1)
        for i in range(n):
            Z[:, i + 1, i] += h[:, i]
        with np.errstate(all='ignore'):
            Fall = resfun(Z.reshape(-1, n)).reshape(len(idx), n + 1, -1)
        F0 = Fall[:, 0]
        Jm = np.transpose((Fall[:, 1:] - F0[:, None, :]) / h[:, :, None], (0, 2, 1))
        rn = np.linalg.norm(Jm, axis=2) + 1e-300
        Fs, Js = F0 / rn, Jm / rn[:, :, None]
        r = np.linalg.norm(Fs, axis=1)
        steps = {}
        for q, i in enumerate(idx):
            if not (np.all(np.isfinite(Fs[q])) and np.all(np.isfinite(Js[q]))):
                active[i] = False
                continue
            resn[i] = r[q]
            if r[q] < tol:
                ok[i] = True
                active[i] = False
                continue
            step = np.linalg.lstsq(Js[q], -Fs[q], rcond=None)[0]
            sn = np.linalg.norm(step)
            if sn > 1.0:
                step /= sn
            steps[q] = step
        if log is not None and it % 20 == 0:
            fin = np.isfinite(resn)
            log('  it %d active %d converged %d min res %.2e' % (it, active.sum(), ok.sum(), resn[fin].min() if fin.any() else np.inf))
        if not steps:
            continue
        qs = sorted(steps)
        lams = (1.0, 0.5, 0.2, 0.05)
        cand = np.array([z[idx[q]] + lam * steps[q] for lam in lams for q in qs])
        with np.errstate(all='ignore'):
            Fc = resfun(cand).reshape(len(lams), len(qs), -1)
        rc = np.linalg.norm(Fc / rn[qs][None, :, :], axis=2)
        rc[~np.isfinite(rc)] = np.inf
        best = np.argmin(rc, axis=0)
        for m, q in enumerate(qs):
            z[idx[q]] = z[idx[q]] + lams[best[m]] * steps[q]
    return z, resn, ok
