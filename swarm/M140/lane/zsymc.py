"""M140: complex symmetric stratum. Complexified Fix of the reversal x {omega_G = l_FG = 0}, w_0 = 6:
K = Kb = kappa, g = -gb = 1.5 i / kappa, Q = -Qb = i beta, Q1 = Qb1 = rho, J = 0 (kappa, beta, rho complex),
constants hF, hFF, omF, lFF, lGG complex. Unknowns y in C^8: (kappa, beta, rho, hF, hFF, omF, lFF, lGG).
Holomorphic equations (the real-slice ones of zsym.py): odd j: (M_j(A,A,A) - M_j(B,B,B)) / 2i; even j: [s^j] Xi_4,
(M_j(A,A,A) + M_j(B,B,B)) / 2, [s^j] L. Counts 1, 4, 5, 8, 9, 12 (J = 1..6): expected dims 7, 4, 3, 0, -1, -4.
A zero for J >= 5 would be an excess point (exceptional symmetric constants), to be continued to higher J.
Usage: zsymc.py n seed Jmax"""
import sys, time, json
import numpy as np
import series_engine as se
import lsq

W0 = 6.0


def to_state(y):
    y = np.atleast_2d(y)
    kap, beta, rho = y[:, 0], y[:, 1], y[:, 2]
    g = 1j * W0 / (4 * kap)
    z0 = np.zeros_like(kap)
    x0 = np.stack([kap, kap, g, -g, 1j * beta, -1j * beta, rho, rho, z0], axis=1)
    consts = np.stack([y[:, 3], y[:, 4], y[:, 5], z0, y[:, 6], z0, y[:, 7]], axis=1)
    return x0, consts


def residuals(y, J, full=False, auto=False):
    x0, consts = to_state(y)
    out = se.phi_series(x0, consts, J=J, extra_k=3)
    a, b = out['a'], out['b']
    cols, autos = [], [out['k'][:, 1]]
    for j in range(1, J + 1):
        MA = se.cubic_AAA(out['M'][:, :, j], a)
        MB = se.cubic_AAA(out['M'][:, :, j], b)
        odd, even = (MA - MB) / 2j, (MA + MB) / 2
        if j % 2:
            cols += [odd]
            autos += [out['Xi'][:, j], even, out['L'][:, j]]
        else:
            cols += [out['Xi'][:, j], even, out['L'][:, j]]
            autos += [odd]
    F = np.stack(cols, axis=1)
    if full:
        return F, np.stack(autos, axis=1), out
    return F


def random_starts(rng, n):
    c = lambda *s: rng.normal(size=s) + 1j * rng.normal(size=s)
    y = np.zeros((n, 8), dtype=complex)
    y[:, 0] = np.exp(0.3 * c(n))
    y[:, 1:3] = c(n, 2)
    y[:, 3] = -np.exp(0.5 * c(n))
    y[:, 4:8] = 3 * c(n, 4)
    return y


if __name__ == '__main__':
    n, seed, Jmax = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    rng = np.random.default_rng(seed)
    y = random_starts(rng, n)
    rows = []
    for J in range(1, Jmax + 1):
        t0 = time.time()
        y, resn, ok = lsq.solve(lambda Y: residuals(Y, J), y, iters=60 if J < 4 else 120)
        F, A, out = residuals(y, J, full=True)
        fin = np.isfinite(resn)
        realish = np.abs(y.imag).max(axis=1) < 1e-8
        print('=== complex symmetric J = %d: converged %d / %d (%.0f s), of which real %d; residual quantiles %s' % (
            J, ok.sum(), len(y), time.time() - t0, (ok & realish).sum(),
            ' '.join('%.2e' % v for v in np.quantile(resn[fin], [0, 0.1, 0.5]))), flush=True)
        if J >= 4:
            for i in np.argsort(resn)[:8]:
                print('  res %.2e auto %.0e |Da| %.2e |Im y| %.1e D2k %s y %s' % (
                    resn[i], np.abs(A[i]).max(), abs(out['Da'][i]), np.abs(y[i].imag).max(),
                    np.round(2 * out['k'][i, 2], 5), np.array2string(y[i], precision=4)), flush=True)
        for i in np.nonzero(ok)[0]:
            rows.append(dict(J=J, y=[[float(v.real), float(v.imag)] for v in y[i]], res=float(resn[i]),
                             Da=float(abs(out['Da'][i])), D2k=[float(out['k'][i, 2].real * 2), float(out['k'][i, 2].imag * 2)]))
        if J < Jmax:
            y = y[ok] if ok.sum() >= 4 else y[np.argsort(resn)[:max(8, ok.sum())]]
    json.dump(rows, open('swarm/M140/lane/runs/zsymc_seed%d.json' % seed, 'w'))
