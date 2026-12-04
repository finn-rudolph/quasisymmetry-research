"""M140: Z_J on the symmetric stratum (Fix of the reversal x symmetric constants omega_G = l_FG = 0).

Fix (M128/M136): K = Kb = kappa, g = i gamma (gamma = w_0/(4 kappa)), Q = i beta, Q1 = Qb1 = rho, J = 0.
Unknowns y (8 real): (log kappa, beta, rho, log(-hF), hFF, omF, lFF, lGG).
There k, Xi_4, L, M_FFF, M_FGG are even and M_FFG, M_GGG odd along the orbit, so Dk = 0, and at odd order j only
Im D^j M(A,A,A) is not automatically zero (a = i gamma/kappa), at even order j: D^j Xi_4, Re D^j M(A,A,A), D^j L.
Conditions through order J: 1, 4, 5, 8, 9 for J = 1..5, so expected dimensions 7, 4, 3, 0, empty.
"""
import sys, time, json
import numpy as np
import zj

SYMIDX = [0, 3, 4, 7, 8, 9, 11, 13]


def embed(y):
    y = np.atleast_2d(y)
    z = np.zeros((y.shape[0], 14))
    z[:, SYMIDX] = y
    return z


def eq_mask(J):
    m = [False]                     # Dk: automatic
    for j in range(1, J + 1):
        if j % 2:
            m += [False, False, True, False]
        else:
            m += [True, True, False, True]
    return np.array(m)


def residuals(y, J, full=False):
    z = embed(y)
    if full:
        F, dg = zj.residuals(z, J, full=True)
        return F[:, eq_mask(J)], F[:, ~eq_mask(J)], dg
    return zj.residuals(z, J)[:, eq_mask(J)]


def solve(y, J, iters=60, tol=1e-12):
    y = y.copy()
    B, n = y.shape
    ok = np.zeros(B, dtype=bool)
    resn = np.full(B, np.inf)
    active = np.ones(B, dtype=bool)
    for it in range(iters):
        idx = np.nonzero(active)[0]
        if len(idx) == 0:
            break
        h = 1e-7 * np.maximum(1.0, np.abs(y[idx]))
        Y = np.repeat(y[idx][:, None, :], n + 1, axis=1)
        for i in range(n):
            Y[:, i + 1, i] += h[:, i]
        Fall = residuals(Y.reshape(-1, n), J).reshape(len(idx), n + 1, -1)
        F0 = Fall[:, 0]
        Jm = np.transpose((Fall[:, 1:] - F0[:, None, :]) / h[:, :, None], (0, 2, 1))
        rn = np.linalg.norm(Jm, axis=2) + 1e-300
        Fs, Js = F0 / rn, Jm / rn[:, :, None]
        r = np.linalg.norm(Fs, axis=1)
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
            y[i] += step
    return y, resn, ok


def random_starts(rng, n):
    y = np.zeros((n, 8))
    y[:, 0] = rng.normal(scale=0.3, size=n)
    y[:, 1:3] = rng.normal(size=(n, 2))
    y[:, 3] = rng.normal(scale=0.7, size=n)
    y[:, 4:8] = rng.normal(scale=3.0, size=(n, 4))
    return y


if __name__ == '__main__':
    n = int(sys.argv[1]); seed = int(sys.argv[2]); Jmax = int(sys.argv[3])
    rng = np.random.default_rng(seed)
    y = random_starts(rng, n)
    rows = []
    for J in range(1, Jmax + 1):
        t0 = time.time()
        y, resn, ok = solve(y, J)
        Fm, Fa, dg = residuals(y, J, full=True)
        print('=== symmetric J = %d: converged %d / %d (%.1f s)' % (J, ok.sum(), len(y), time.time() - t0), flush=True)
        for i in np.nonzero(ok)[0]:
            print('  res %.0e D2k %+.5e k %.4f hF %+.5f |Da| %.2e det %.1e auto %.0e y %s' % (
                resn[i], dg['D2k'][i], dg['k'][i], dg['hF'][i], dg['Da'][i], dg['detA0'][i],
                np.abs(Fa[i]).max(), np.array2string(y[i], precision=5)), flush=True)
            rows.append(dict(J=J, y=y[i].tolist(), D2k=float(dg['D2k'][i]), res=float(resn[i]), Da=float(dg['Da'][i])))
        s = dg['D2k'][ok]
        print('  D2k > 0: %d, < 0: %d' % ((s > 0).sum(), (s < 0).sum()), flush=True)
        if not ok.any():
            break
        y = y[ok]
    json.dump(rows, open('swarm/M140/lane/runs/zsym_seed%d.json' % seed, 'w'))
