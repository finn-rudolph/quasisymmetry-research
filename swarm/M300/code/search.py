"""M300: multistart search for real points of V_sigma = Fix cap {xi_2 = xi_4 = ... = 0} in the chart k = 1.

Unknowns w = (gam, bet, rho, hF, hFF, omF, lFF, lGG) (8).  Equations: xi_2m(w) = 0, m = 1..8 (square), by damped Newton
with row equilibration (the xi_2m span many orders of magnitude) and finite-difference Jacobians, in float64 batches
(engine A, eng.series_np).  Killing points (a 4-dimensional family on which every xi_2m vanishes) are deflated:
the residual is divided by |KC|^P.  Each converged point is then tested on xi_18, xi_20, xi_22 (not used by Newton):
d_m = |xi_2m| / |grad xi_2m| is the distance to the zero set of that equation in first order; a point of V_sigma has
d_m at rounding level, a spurious root of the square system has d_m = O(1).

Usage: swarm/sw run M300 swarm/M300/code/search.py <mode> ...
   basin <point: conic|conic2|pstar> <eps> <ntry> [seed]
   scan <seed> <nbatch> <batchsize> <box: A|B|...> <outfile>
"""
import json
import sys
import time

import numpy as np

sys.path.insert(0, 'swarm/M300/code')
import eng  # noqa: E402

MSQ = 8          # equations used by Newton: xi_2 .. xi_16
MCHK = 11        # checks up to xi_22
PDEF = 2         # deflation power
NAMES = ['gam', 'bet', 'rho', 'hF', 'hFF', 'omF', 'lFF', 'lGG']
BOXES = {
    # (low, high) per unknown; hF < 0 (elliptic)
    'A': ([-1, -1, -1, -3, -8, -8, -8, -8], [1, 1, 1, 0, 8, 8, 8, 8]),
    'B': ([-0.3, -0.3, -0.3, -1, -3, -6, -6, -8], [0.3, 0.3, 0.3, 0, 3, 6, 6, 8]),
    'C': ([-3, -3, -3, -6, -15, -15, -15, -15], [3, 3, 3, 0, 15, 15, 15, 15]),
}


def to_k1(z):
    """z = (k, gam, bet, rho, hF, hFF, omF, lFF, lGG) -> w in the chart k = 1 (weights 2,1,2,2,2,0,0,-2)."""
    k = z[0]
    return np.array([z[1]/k**2, z[2]/k, z[3]/k**2, z[4]/k**2, z[5]/k**2, z[6], z[7], z[8]*k**2], float)


def full(w):
    w = np.atleast_2d(w)
    return np.concatenate([np.ones((w.shape[0], 1)), w], axis=1)


def F(w, M=MSQ, deflate=True):
    """rows: xi_2..xi_2M (deflated), KC norm, raw xi (B, 2M+1)."""
    with np.errstate(all='ignore'):
        r, kc, xi = eng.resid_np(full(w), M)
        kn = np.sqrt(np.sum(kc**2, axis=1))
        if deflate:
            r = r * (1 + 1 / kn**PDEF)[:, None]
    return r, kn, xi


def jac(w, r0, M, deflate, h=1e-6):
    B, n = w.shape
    W = np.repeat(w, n, axis=0)
    step = h * np.maximum(1.0, np.abs(w))
    idx = np.arange(B * n)
    W[idx, idx % n] += step.reshape(-1)
    r, _, _ = F(W, M, deflate)
    return (r.reshape(B, n, -1) - r0[:, None, :]).transpose(0, 2, 1) / step[:, None, :]


def newton(w0, iters=60, deflate=True, tol=1e-11, verbose=False):
    """Row-equilibrated damped Newton on xi_2..xi_16.  Returns w, status (1 converged, 0 not, -1 failed), merit."""
    w = np.array(w0, float)
    B, n = w.shape
    status = np.zeros(B, int)
    merit = np.full(B, np.inf)
    r, kn, _ = F(w, MSQ, deflate)
    fracs = np.array([1.0, 0.5, 0.25, 0.0625])
    for it in range(iters):
        act = np.where(status == 0)[0]
        if len(act) == 0:
            break
        wa, ra = w[act], r[act]
        bad = ~np.all(np.isfinite(ra), axis=1)
        J = jac(wa, ra, MSQ, deflate)
        bad |= ~np.all(np.isfinite(J.reshape(len(act), -1)), axis=1)
        J[bad] = np.eye(MSQ, n)
        ra = np.where(bad[:, None], 1.0, ra)
        D = 1 / np.maximum(np.sqrt(np.sum(J**2, axis=2)), 1e-300)          # row scales
        Js, rs = J * D[:, :, None], ra * D
        m0 = np.sqrt(np.sum(rs**2, axis=1))
        # least-squares step with a small relative Tikhonov term
        lam = 1e-12
        A = np.einsum('bij,bik->bjk', Js, Js) + lam * np.eye(n)[None]
        g = np.einsum('bij,bi->bj', Js, rs)
        try:
            d = -np.linalg.solve(A, g[:, :, None])[:, :, 0]
        except np.linalg.LinAlgError:
            d = -np.stack([np.linalg.lstsq(A[i], g[i], rcond=None)[0] for i in range(len(act))])
        d = np.where(np.isfinite(d), d, 0.0)
        # trust region: at most 0.5 * (1 + |w|) per step
        sc = np.max(np.abs(d) / (0.5 * (1 + np.abs(wa))), axis=1)
        d = d / np.maximum(1.0, sc)[:, None]
        # line search on the row-scaled norm (D frozen)
        Wt = (wa[:, None, :] + fracs[None, :, None] * d[:, None, :]).reshape(-1, n)
        rt, knt, _ = F(Wt, MSQ, deflate)
        rt = rt.reshape(len(act), len(fracs), -1)
        mt = np.sqrt(np.sum((rt * D[:, None, :])**2, axis=2))
        mt = np.where(np.isfinite(mt), mt, np.inf)
        best = np.argmin(mt, axis=1)
        mb = mt[np.arange(len(act)), best]
        ok = (mb < m0) & ~bad
        wn = Wt.reshape(len(act), len(fracs), n)[np.arange(len(act)), best]
        rn = rt[np.arange(len(act)), best]
        w[act[ok]] = wn[ok]
        r[act[ok]] = rn[ok]
        stepsize = np.max(np.abs(wn - wa) / (1 + np.abs(wa)), axis=1)
        merit[act] = np.where(ok, mb, m0)
        conv = ok & (stepsize < tol) | (m0 < 1e-13)
        status[act[conv]] = 1
        status[act[bad | (~ok & ~conv)]] = -1          # no descent: stalled
        out = np.any(np.abs(w[act]) > 60, axis=1)
        status[act[out & ~conv]] = -1
        if verbose:
            print('  it %2d: active %d, conv %d, fail %d, median merit %.2e' % (it, len(act), np.sum(status == 1), np.sum(status == -1), np.median(m0)), flush=True)
    return w, status, merit


def checks(w):
    """d_m = |xi_2m| / |grad xi_2m| for m = 1..MCHK (undeflated), the Killing norm, and the series-radius indicator."""
    r, kn, xi = F(w, MCHK, deflate=False)
    J = jac(w, r, MCHK, False)
    gn = np.sqrt(np.sum(J**2, axis=2))
    return np.abs(r) / np.maximum(gn, 1e-300), kn, xi


if __name__ == '__main__':
    mode = sys.argv[1]
    T0 = time.time()
    if mode == 'basin':
        import pts
        name, eps, ntry = sys.argv[2], float(sys.argv[3]), int(sys.argv[4])
        seed = int(sys.argv[5]) if len(sys.argv) > 5 else 0
        z = {'conic': lambda: pts.conic()[0], 'pstar': lambda: pts.pstar(1, 1)}[name]()
        w0 = to_k1([float(v) for v in z])
        print('%s in the chart k = 1: w = %s' % (name, np.array2string(w0, precision=8)))
        d, kn, xi = checks(w0[None])
        print('   d_m (m = 1..%d): %s   |KC| = %.3e' % (MCHK, np.array2string(d[0], precision=1), kn[0]))
        rng = np.random.default_rng(seed)
        for dfl in (False, True):
            W = w0[None] + eps * rng.normal(size=(ntry, 8)) * np.maximum(np.abs(w0), 0.05)[None]
            w, st, me = newton(W, deflate=dfl, verbose=False)
            dist = np.max(np.abs(w - w0[None]) / np.maximum(np.abs(w0), 0.05)[None], axis=1)
            dd, kn, _ = checks(w)
            back = (st == 1) & (dist < 1e-5)
            other = (st == 1) & ~back
            print('  eps = %g (relative, floor 0.05), deflation %s: back to the point %d/%d, converged elsewhere %d, failed %d  (%.0f s)'
                  % (eps, dfl, back.sum(), ntry, other.sum(), (st != 1).sum(), time.time() - T0), flush=True)
            for i in np.where(other)[0][:6]:
                print('     elsewhere: w = %s |KC| = %.2e d_9..11 = %s' % (np.array2string(w[i], precision=5), kn[i], np.array2string(dd[i, 8:], precision=1)))
    elif mode == 'scan':
        seed, nb, bs, box, outf = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5], sys.argv[6]
        lo, hi = (np.array(v, float) for v in BOXES[box])
        rng = np.random.default_rng(seed)
        tot = dict(starts=0, conv=0, kill=0, fail=0)
        roots = []
        for b in range(nb):
            W = lo + (hi - lo) * rng.random((bs, 8))
            w, st, me = newton(W)
            cv = np.where(st == 1)[0]
            tot['starts'] += bs
            tot['fail'] += int((st != 1).sum())
            if len(cv):
                d, kn, xi = checks(w[cv])
                for i, j in enumerate(cv):
                    if not np.all(np.isfinite(d[i])):
                        continue
                    if kn[i] < 1e-6:
                        tot['kill'] += 1
                        continue
                    tot['conv'] += 1
                    roots.append(dict(w=w[j].tolist(), start=W[j].tolist(), kc=float(kn[i]), d=d[i].tolist(), xi0=float(xi[i, 0])))
            json.dump(dict(box=box, seed=seed, tot=tot, roots=roots, time=time.time() - T0), open(outf, 'w'))
            print('batch %d/%d: %s, %.0f s' % (b + 1, nb, tot, time.time() - T0), flush=True)
        print('done %.0f s' % (time.time() - T0))
