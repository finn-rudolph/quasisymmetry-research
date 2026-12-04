"""M140: real points of Z_J = {Dk = 0, D Phi = ... = D^J Phi = 0} on the real guarded elliptic chart.

Unknowns z (14 real): (log kappa, Re g, Re Q, Im Q, Re Q1, Im Q1, J, log(-hF), hFF, omF, omG, lFF, lFG, lGG);
frame K = Kb = kappa > 0, w_0 = 6 (Im g = w_0/(4 kappa)), hF = -exp(z[7]) < 0 (elliptic).
Equations (1 + 4J real): [s^1]k; for j = 1..J: [s^j]Xi_4, Re/Im [s^j]M(A,A,A), [s^j]L   (A = (1, a(0))).
On {D^i Phi = 0, i < j} the mixed parts [s^j]M(A,A,B), [s^j]M(A,B,B) vanish identically (X75), and
[s^j]M(B,B,B) = conj([s^j]M(A,A,A)) on real data; both are reported as checks.
Solver: Gauss-Newton with minimum-norm steps (rows scaled by their gradient norms), damped, from random starts,
staged J = 1, 2, 3 (each stage starts from the previous stage's solution).
"""
import sys
import time
import json

import numpy as np

import series_engine as se

W0 = 6.0


def to_state(z):
    z = np.atleast_2d(z).copy()
    zz = z.copy()
    zz[:, 7] = -np.exp(z[:, 7])
    return se.real_state(zz, W0)


def residuals(z, J, full=False):
    x0, consts = to_state(z)
    out = se.phi_series(x0, consts, J=max(J, 1), extra_k=3)
    a = out['a']
    b = out['b']
    cols = [out['k'][:, 1].real]
    for j in range(1, J + 1):
        MA = se.cubic_AAA(out['M'][:, :, j], a)
        cols += [out['Xi'][:, j].real, MA.real, MA.imag, out['L'][:, j].real]
    F = np.stack(cols, axis=1)
    if not full:
        return F
    diag = {}
    diag['D2k'] = 2 * out['k'][:, 2].real
    diag['D3k'] = 6 * out['k'][:, 3].real
    diag['k'] = out['k'][:, 0].real
    diag['Da'] = np.abs(out['Da'])
    diag['detA0'] = np.abs(out['detA0'])
    diag['hF'] = -np.exp(z[:, 7])
    # checks: mixed parts and B-part conjugacy at the top order, imaginary parts
    chk = []
    for j in range(1, J + 1):
        Mj = out['M'][:, :, j]
        MA = se.cubic_AAA(Mj, a)
        MB = se.cubic_AAA(Mj, b)
        nrm = np.abs(out['M'][:, :, 0]).max(axis=1) + 1e-300
        A_ = np.stack([np.ones_like(a), a], 1)
        B_ = np.stack([np.ones_like(b), b], 1)
        def tri(X, Y, Z):
            idx = [(0, 0, 0), (0, 0, 1), (0, 1, 1), (1, 1, 1)]
            # symmetric trilinear form from components (FFF, FFG, FGG, GGG)
            tot = 0
            for p in range(2):
                for q in range(2):
                    for r in range(2):
                        n1 = p + q + r
                        tot = tot + Mj[:, n1] * X[:, p] * Y[:, q] * Z[:, r]
            return tot
        chk.append([np.abs(tri(A_, A_, B_)) / nrm, np.abs(tri(A_, B_, B_)) / nrm,
                    np.abs(MB - np.conj(MA)) / nrm, np.abs(out['Xi'][:, j].imag) / (np.abs(out['Xi'][:, 0]) + 1e-300),
                    np.abs(Mj).max(axis=1) / nrm])
    diag['checks'] = chk
    diag['Phi0'] = np.stack([out['Xi'][:, 0].real, out['L'][:, 0].real] + [out['M'][:, c, 0].real for c in range(4)], 1)
    return F, diag


def jacobian(z, J, F0=None):
    """forward differences, batched: (B, m, 14)."""
    B, n = z.shape
    h = 1e-7 * np.maximum(1.0, np.abs(z))
    Z = np.repeat(z[:, None, :], n + 1, axis=1)
    for i in range(n):
        Z[:, i + 1, i] += h[:, i]
    Fall = residuals(Z.reshape(-1, n), J).reshape(B, n + 1, -1)
    F0 = Fall[:, 0]
    Jm = (Fall[:, 1:] - F0[:, None, :]) / h[:, :, None]
    return F0, np.transpose(Jm, (0, 2, 1))


def solve(z, J, iters=40, tol=1e-12, verbose=False):
    """damped min-norm Gauss-Newton on scaled rows; returns z, scaled residual norm, converged flag."""
    z = z.copy()
    B = z.shape[0]
    status = np.zeros(B, dtype=bool)
    lam = np.ones(B)
    res_hist = []
    active = np.ones(B, dtype=bool)
    resn = np.full(B, np.inf)
    for it in range(iters):
        idx = np.nonzero(active)[0]
        if len(idx) == 0:
            break
        F, Jm = jacobian(z[idx], J)
        good = np.all(np.isfinite(F), axis=1) & np.all(np.isfinite(Jm), axis=(1, 2))
        rn = np.linalg.norm(Jm, axis=2) + 1e-300            # row norms
        Fs = F / rn
        Js = Jm / rn[:, :, None]
        r = np.linalg.norm(Fs, axis=1)
        resn[idx] = np.where(good, r, np.inf)
        for q, i in enumerate(idx):
            if not good[q]:
                active[i] = False
                continue
            if r[q] < tol:
                status[i] = True
                active[i] = False
                continue
            step = np.linalg.lstsq(Js[q], -Fs[q], rcond=None)[0]
            s = lam[i]
            # cap step length
            sn = np.linalg.norm(step)
            if sn > 1.0:
                step = step / sn
            z[i] = z[i] + s * step
        if verbose:
            print('it', it, 'active', active.sum(), 'conv', status.sum(), 'median res',
                  np.median(resn[np.isfinite(resn)]) if np.isfinite(resn).any() else None, flush=True)
    return z, resn, status


def random_starts(rng, n):
    z = np.zeros((n, 14))
    z[:, 0] = rng.normal(scale=0.3, size=n)            # log kappa
    z[:, 1] = rng.normal(size=n)                        # Re g
    z[:, 2:4] = rng.normal(size=(n, 2))                 # Q
    z[:, 4:6] = rng.normal(size=(n, 2))                 # Q1
    z[:, 6] = rng.normal(size=n)                        # J
    z[:, 7] = rng.normal(scale=0.7, size=n)             # log(-hF)
    z[:, 8:14] = rng.normal(scale=3.0, size=(n, 6))     # other constants
    return z


if __name__ == '__main__':
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    Jmax = int(sys.argv[3]) if len(sys.argv) > 3 else 3
    rng = np.random.default_rng(seed)
    z = random_starts(rng, n)
    for J in range(1, Jmax + 1):
        t0 = time.time()
        z, resn, ok = solve(z, J, verbose=True)
        F, dg = residuals(z, J, full=True)
        print('=== J =', J, 'converged', ok.sum(), '/', n, 'time', round(time.time() - t0, 1), flush=True)
        for i in range(n):
            if not ok[i]:
                continue
            print('  pt %d res %.1e D2k %+.4e D3k %+.3e k %.4f hF %.4f |Da| %.2e detA0 %.2e chk %s' % (
                i, resn[i], dg['D2k'][i], dg['D3k'][i], dg['k'][i], dg['hF'][i], dg['Da'][i], dg['detA0'][i],
                ' '.join('%.0e' % max(c[i] for c in ch) for ch in dg['checks'])), flush=True)
        np.save('/tmp/claude-1000/s/095860134357/scratchpad/zj_J%d_seed%d.npy' % (J, seed), np.concatenate([z, ok[:, None], resn[:, None]], 1))
        z = z[ok] if ok.any() else z
        n = len(z)
        if not ok.any():
            print('no converged points; stop')
            break
