"""M140: complex search for points of Z'_J = {D Phi = ... = D^J Phi = 0} (no condition on k), constants free.

Complexified chart, bars independent; frame fixed by K = Kb = kappa (complex rotation), w_0 = 6:
gb = g - i w_0 / (2 kappa). Unknowns (14 complex): kappa, g, Q, Qb, Q1, Qb1, J, hF, hFF, omF, omG, lFF, lFG, lGG.
Equations, holomorphic (4 per order): [s^j] Xi_4, [s^j] M(A,A,A), [s^j] M(B,B,B), [s^j] L.
Expected dimension 14 - 4J off Killing: 10, 6, 2, -2, -6 for J = 1..5; a point of Z'_J for J >= 4 found by Newton would
lie on an excess component (exceptional constants). Optionally add Dk = 0 ('k' flag): expected 13 - 4J.
Gauss-Newton with minimum-norm complex steps, rows scaled by gradient norms, forward differences (holomorphic).
Usage: zc.py n seed Jmax [k]
"""
import sys, time, json
import numpy as np
import series_engine as se

W0 = 6.0


def to_state(w):
    w = np.atleast_2d(w)
    kap = w[:, 0]
    g = w[:, 1]
    gb = g - 1j * W0 / (2 * kap)
    x0 = np.stack([kap, kap, g, gb, w[:, 2], w[:, 3], w[:, 4], w[:, 5], w[:, 6]], axis=1)
    return x0, w[:, 7:14].copy()


def residuals(w, J, withk=False, full=False):
    x0, consts = to_state(w)
    out = se.phi_series(x0, consts, J=J, extra_k=3)
    a, b = out['a'], out['b']
    cols = [out['k'][:, 1]] if withk else []
    for j in range(1, J + 1):
        cols += [out['Xi'][:, j], se.cubic_AAA(out['M'][:, :, j], a), se.cubic_AAA(out['M'][:, :, j], b),
                 out['L'][:, j]]
    F = np.stack(cols, axis=1)
    if full:
        return F, out
    return F


def solve(w, J, withk=False, iters=60, tol=1e-12):
    w = w.copy()
    B, n = w.shape
    ok = np.zeros(B, dtype=bool)
    resn = np.full(B, np.inf)
    active = np.ones(B, dtype=bool)
    for it in range(iters):
        idx = np.nonzero(active)[0]
        if len(idx) == 0:
            break
        h = 1e-7 * np.maximum(1.0, np.abs(w[idx]))
        W = np.repeat(w[idx][:, None, :], n + 1, axis=1)
        for i in range(n):
            W[:, i + 1, i] += h[:, i]
        with np.errstate(all='ignore'):
            Fall = residuals(W.reshape(-1, n), J, withk).reshape(len(idx), n + 1, -1)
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
        if not steps:
            continue
        # backtracking: try multipliers, keep the best scaled residual
        qs = sorted(steps)
        lams = (1.0, 0.5, 0.2, 0.05)
        cand = np.array([w[idx[q]] + lam * steps[q] for lam in lams for q in qs])
        with np.errstate(all='ignore'):
            Fc = residuals(cand, J, withk).reshape(len(lams), len(qs), -1)
        rc = np.linalg.norm(Fc / rn[qs][None, :, :], axis=2)
        rc[~np.isfinite(rc)] = np.inf
        best = np.argmin(rc, axis=0)
        for m, q in enumerate(qs):
            w[idx[q]] = w[idx[q]] + lams[best[m]] * steps[q]
    return w, resn, ok


def random_starts(rng, n):
    c = lambda *s: rng.normal(size=s) + 1j * rng.normal(size=s)
    w = np.zeros((n, 14), dtype=complex)
    w[:, 0] = np.exp(0.3 * c(n))
    w[:, 1:7] = c(n, 6)
    w[:, 7] = -np.exp(0.5 * c(n))
    w[:, 8:14] = 3 * c(n, 6)
    return w


if __name__ == '__main__':
    n, seed, Jmax = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    withk = len(sys.argv) > 4 and sys.argv[4] == 'k'
    rng = np.random.default_rng(seed)
    w = random_starts(rng, n)
    rows = []
    for J in range(1, Jmax + 1):
        t0 = time.time()
        w, resn, ok = solve(w, J, withk, iters=60 if J < 3 else 150)
        F, out = residuals(w, J, withk, full=True)
        fin = np.isfinite(resn)
        print('=== complex Z\'_%d%s: converged %d / %d (%.0f s); scaled residual quantiles (finite): %s' % (
            J, ' with Dk = 0' if withk else '', ok.sum(), len(w), time.time() - t0,
            np.array2string(np.quantile(resn[fin], [0, 0.1, 0.5]) if fin.any() else np.array([]), precision=2)),
            flush=True)
        for i in np.nonzero(ok)[0]:
            rows.append(dict(J=J, w=[[float(v.real), float(v.imag)] for v in w[i]], res=float(resn[i]),
                             Da=float(abs(out['Da'][i])), Db=float(abs(out['Db'][i])),
                             Dk=float(abs(out['k'][i, 1])), det=float(abs(out['detA0'][i]))))
        if J >= 4:
            for i in np.nonzero(ok)[0]:
                print('  CANDIDATE res %.1e |Da| %.2e |Db| %.2e |Dk| %.2e |det| %.1e w %s' % (
                    resn[i], abs(out['Da'][i]), abs(out['Db'][i]), abs(out['k'][i, 1]), abs(out['detA0'][i]),
                    np.array2string(w[i], precision=4)), flush=True)
        if J < Jmax:
            if ok.any():
                w = w[ok]
            else:
                print('no converged points; continue with the least-squares points', flush=True)
                w = w[np.isfinite(resn)]
    json.dump(rows, open('swarm/M140/lane/runs/zc_seed%d%s.json' % (seed, '_k' if withk else ''), 'w'))
