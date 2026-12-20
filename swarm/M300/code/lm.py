"""M300: multistart search for real points of V_sigma = Fix cap {xi_2 = xi_4 = ... = 0} in the chart k = 1.

Unknowns w = (gam, bet, rho, hF, hFF, omF, lFF, lGG) (8).  Residual: xi_2m(w), m = 1..10 (10 equations), divided by
the Killing deflation |KC|^2/(1 + |KC|^2).  Solver: Levenberg-Marquardt on the row-equilibrated system (rows scaled by
the norms of their gradients, refreshed at every accepted step), steps by SVD, complex-step Jacobians (exact to
rounding), float64 batches (engine A).  The conic has two soft directions (singular values 1e-7, 2e-8 of the
row-scaled Jacobian, family_conic.txt), so float64 does not converge to a point but into a flat valley: every end
point with scaled residual < CAND is written out as a candidate; polish.py decides in mpmath.

Usage: swarm/sw run M300 swarm/M300/code/lm.py basin <conic|pstar> <eps> <ntry> [seed]
       swarm/sw run M300 swarm/M300/code/lm.py scan <box> <seed> <nbatch> <batchsize> <outfile.jsonl> [seconds]
"""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[_v] = '1'
import json  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402

import numpy as np  # noqa: E402

sys.path.insert(0, 'swarm/M300/code')
import eng  # noqa: E402

M = 10
CAND = 1e-6
FLOOR = float(os.environ.get('M300_FLOOR', '0'))      # 0: no floors; else |gam|, |bet| >= FLOOR, hF <= -FLOOR
NAMES = ['gam', 'bet', 'rho', 'hF', 'hFF', 'omF', 'lFF', 'lGG']
BOXES = {
    'A': ([-1, -1, -1, -3, -8, -8, -8, -8], [1, 1, 1, 0, 8, 8, 8, 8]),
    'B': ([-0.3, -0.3, -0.3, -1, -3, -6, -6, -8], [0.3, 0.3, 0.3, 0, 3, 6, 6, 8]),
    'C': ([-3, -3, -3, -6, -15, -15, -15, -15], [3, 3, 3, 0, 15, 15, 15, 15]),
}


def to_k1(z):
    k = z[0]
    return np.array([z[1]/k**2, z[2]/k, z[3]/k**2, z[4]/k**2, z[5]/k**2, z[6], z[7], z[8]*k**2], float)


def F(w, deflate=True):
    with np.errstate(all='ignore'):
        z = np.concatenate([np.ones((w.shape[0], 1)), w], axis=1)
        r, kc, xi = eng.resid_np(z, M)
        kn2 = np.sum(kc**2, axis=1)
        if deflate:
            r = r * (1 + 1 / kn2)[:, None]
    return r, np.sqrt(np.abs(kn2))


def jac(w, deflate=True, h=1e-25):
    """complex-step Jacobian (B, M, 8): exact to rounding, no cancellation (the sigma-chart is real-analytic)"""
    B, n = w.shape
    Wc = np.repeat(w, n, axis=0).astype(complex)
    idx = np.arange(B * n)
    Wc[idx, idx % n] += 1j * h
    r, _ = F(Wc, deflate)
    return (r.imag / h).reshape(B, n, -1).transpose(0, 2, 1)


def gn(w0, iters=60, deflate=True, verbose=False, delta0=0.2):
    """Gauss-Newton with a separate cap on every singular direction.  Rows are scaled to norm 1, columns by
    |w_i| + 0.02 (relative steps).  The step is -sum_i v_i (u_i . r)/s_i with each coefficient capped at delta: the
    stiff directions take their full Newton step, the soft ones (singular values down to 1e-8) move at most delta
    per iteration.  Returns w, scaled residual norm, |KC|, alive, final cap."""
    w = np.array(w0, float)
    B, n = w.shape
    r, kn = F(w, deflate)
    alive = np.all(np.isfinite(r), axis=1)
    done = ~alive
    dl = np.full(B, delta0)
    cost = np.full(B, np.inf)
    J = np.zeros((B, M, n))
    D = np.ones((B, M))
    need = alive.copy()
    for it in range(iters):
        ix = np.where(need & ~done)[0]
        if len(ix):
            Jn = jac(w[ix], deflate)
            bad = ~np.all(np.isfinite(Jn.reshape(len(ix), -1)), axis=1)
            Jn[bad] = 0.0
            J[ix] = Jn
            D[ix] = 1 / np.maximum(np.sqrt(np.sum(Jn**2, axis=2)), 1e-300)
            cost[ix] = np.sum((r[ix] * D[ix])**2, axis=1)
            done[ix[bad]] = True
            alive[ix[bad]] = False
            need[ix] = False
        act = np.where(~done)[0]
        if len(act) == 0:
            break
        C = np.abs(w[act]) + 0.02
        Js = J[act] * D[act][:, :, None] * C[:, None, :]
        rs = r[act] * D[act]
        U, s, Vt = np.linalg.svd(Js, full_matrices=False)
        a = -np.einsum('bij,bi->bj', U, rs) / np.maximum(s, 1e-300)
        a = np.clip(a, -dl[act][:, None], dl[act][:, None])
        d = np.einsum('bji,bj->bi', Vt, a) * C
        wt = w[act] + d
        rt, knt = F(wt, deflate)
        ct = np.sum((rt * D[act])**2, axis=1)
        ct = np.where(np.isfinite(ct), ct, np.inf)
        ok = ct < cost[act]
        a_ok = act[ok]
        w[a_ok] = wt[ok]
        r[a_ok] = rt[ok]
        kn[a_ok] = knt[ok]
        need[a_ok] = True
        dl[a_ok] = np.minimum(dl[a_ok] * 1.5, 0.3)
        dl[act[~ok]] *= 0.4
        small = np.max(np.abs(a), axis=1) < 1e-9
        done[act[(dl[act] < 1e-9) | (small & ok) | (np.sqrt(cost[act]) < 1e-14)]] = True
        done[act[np.any(np.abs(w[act]) > 80, axis=1)]] = True
        if verbose:
            print('  it %2d: active %d, median scaled residual %.2e, min %.2e, median cap %.1e' % (it, len(act), np.sqrt(np.median(cost[act])), np.sqrt(np.min(cost[act])), np.median(dl[act])), flush=True)
    ix = np.where(alive)[0]
    res = np.full(B, np.inf)
    if len(ix):
        r2, kn2 = F(w[ix], deflate)
        J2 = jac(w[ix], deflate)
        D2 = 1 / np.maximum(np.sqrt(np.sum(J2**2, axis=2)), 1e-300)
        res[ix] = np.sqrt(np.sum((r2 * D2)**2, axis=1))
        kn[ix] = kn2
    res = np.where(np.isfinite(res), res, np.inf)
    return w, res, kn, alive


def lm(w0, iters=60, deflate=True, verbose=False):
    """Returns w, scaled residual norm, |KC|, alive mask."""
    w = np.array(w0, float)
    B, n = w.shape
    r, kn = F(w, deflate)
    alive = np.all(np.isfinite(r), axis=1)
    J = np.zeros((B, M, n))
    D = np.ones((B, M))
    cost = np.full(B, np.inf)
    lam = np.full(B, 1e-2)
    need = alive.copy()                 # Jacobian to be refreshed
    done = ~alive
    for it in range(iters):
        ix = np.where(need & ~done)[0]
        if len(ix):
            Jn = jac(w[ix], deflate)
            bad = ~np.all(np.isfinite(Jn.reshape(len(ix), -1)), axis=1)
            Jn[bad] = 0.0
            J[ix] = Jn
            D[ix] = 1 / np.maximum(np.sqrt(np.sum(Jn**2, axis=2)), 1e-300)
            cost[ix] = np.sum((r[ix] * D[ix])**2, axis=1)
            done[ix[bad]] = True
            alive[ix[bad]] = False
            need[ix] = False
        act = np.where(~done)[0]
        if len(act) == 0:
            break
        Js = J[act] * D[act][:, :, None]
        rs = r[act] * D[act]
        U, s, Vt = np.linalg.svd(Js, full_matrices=False)
        c = np.einsum('bij,bi->bj', U, rs)
        la = lam[act][:, None] * s[:, :1]**2
        d = -np.einsum('bji,bj->bi', Vt, c * s / (s**2 + la))
        sc = np.max(np.abs(d) / (0.3 * (np.abs(w[act]) + 0.05)), axis=1)
        d = d / np.maximum(1.0, sc)[:, None]
        wt = w[act] + d
        if FLOOR:
            # keep off the chart boundary Q(0) = 0 (bet), the W = 0 locus (gam) and the parabolic boundary hF = 0
            wt[:, 0] = np.where(np.abs(wt[:, 0]) < FLOOR, np.copysign(FLOOR, wt[:, 0]), wt[:, 0])
            wt[:, 1] = np.where(np.abs(wt[:, 1]) < FLOOR, np.copysign(FLOOR, wt[:, 1]), wt[:, 1])
            wt[:, 3] = np.minimum(wt[:, 3], -FLOOR)
        rt, knt = F(wt, deflate)
        ct = np.sum((rt * D[act])**2, axis=1)
        ct = np.where(np.isfinite(ct), ct, np.inf)
        ok = ct < cost[act]
        a_ok = act[ok]
        w[a_ok] = wt[ok]
        r[a_ok] = rt[ok]
        kn[a_ok] = knt[ok]
        need[a_ok] = True
        lam[a_ok] = np.maximum(lam[a_ok] / 10, 1e-26)
        lam[act[~ok]] *= 6
        small = np.max(np.abs(d) / (np.abs(w[act]) + 0.05), axis=1) < 1e-10
        done[act[(lam[act] > 1e8) | (small & ok) | (np.sqrt(cost[act]) < 1e-12)]] = True
        done[act[np.any(np.abs(w[act]) > 80, axis=1)]] = True
        if verbose:
            print('  it %2d: active %d, median scaled residual %.2e, min %.2e' % (it, len(act), np.sqrt(np.median(cost[act])), np.sqrt(np.min(cost[act]))), flush=True)
    # final scaled residual with a fresh Jacobian
    ix = np.where(alive)[0]
    res = np.full(B, np.inf)
    if len(ix):
        r2, kn2 = F(w[ix], deflate)
        J2 = jac(w[ix], deflate)
        D2 = 1 / np.maximum(np.sqrt(np.sum(J2**2, axis=2)), 1e-300)
        res[ix] = np.sqrt(np.sum((r2 * D2)**2, axis=1))
        kn[ix] = kn2
    res = np.where(np.isfinite(res), res, np.inf)
    return w, res, kn, alive


if __name__ == '__main__':
    mode = sys.argv[1]
    T0 = time.time()
    if mode == 'basin':
        import pts
        name, eps, ntry = sys.argv[2], float(sys.argv[3]), int(sys.argv[4])
        seed = int(sys.argv[5]) if len(sys.argv) > 5 else 0
        z = pts.conic()[0] if name == 'conic' else pts.pstar(1, 1)
        w0 = to_k1([float(v) for v in z])
        print('%s in the chart k = 1: w = %s' % (name, np.array2string(w0, precision=8)))
        rng = np.random.default_rng(seed)
        W = w0[None] + eps * rng.normal(size=(ntry, 8)) * np.maximum(np.abs(w0), 0.05)[None]
        dfl = (sys.argv[6] != '0') if len(sys.argv) > 6 else True
        print('deflation of the Killing family: %s' % dfl)
        solver = gn if (len(sys.argv) > 7 and sys.argv[7] == 'gn') else lm
        print('solver: %s' % solver.__name__)
        w, res, kn, alive = solver(W, deflate=dfl, verbose=False)
        dist = np.max(np.abs(w - w0[None]) / np.maximum(np.abs(w0), 0.05)[None], axis=1)
        print('eps = %g (relative, floor 0.05): %d starts, scaled residual < %g: %d;  %.0f s' % (eps, ntry, CAND, np.sum(res < CAND), time.time() - T0))
        for i in np.argsort(res)[:ntry]:
            print('   res %.2e  |KC| %.2e  distance to the point (relative, max) %.2e' % (res[i], kn[i], dist[i]))
    elif mode == 'scan':
        box, seed, nb, bs, outf = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
        tmax = float(sys.argv[7]) if len(sys.argv) > 7 else 1e9
        lo, hi = (np.array(v, float) for v in BOXES[box])
        rng = np.random.default_rng(seed)
        nstart = ncand = ndead = 0
        hist = np.zeros(16, int)
        with open(outf, 'a') as fh:
            for b in range(nb):
                W = lo + (hi - lo) * rng.random((bs, 8))
                w, res, kn, alive = lm(W)
                nstart += bs
                ndead += int((~alive).sum())
                lg = np.clip(np.floor(-np.log10(np.maximum(res[np.isfinite(res)], 1e-15))), 0, 15).astype(int)
                hist += np.bincount(lg, minlength=16)
                for i in np.where(res < CAND)[0]:
                    ncand += 1
                    atf = bool(FLOOR and (min(abs(w[i, 0]), abs(w[i, 1])) <= FLOOR * (1 + 1e-9) or w[i, 3] >= -FLOOR * (1 + 1e-9)))
                    fh.write(json.dumps(dict(box=box, seed=seed, batch=b, w=w[i].tolist(), start=W[i].tolist(), res=float(res[i]), kc=float(kn[i]),
                                             floor=FLOOR, at_floor=atf)) + '\n')
                fh.flush()
                print('box %s seed %d batch %d: starts %d, dead %d, candidates %d, histogram of -log10(res): %s  (%.0f s)'
                      % (box, seed, b + 1, nstart, ndead, ncand, hist.tolist(), time.time() - T0), flush=True)
                if time.time() - T0 > tmax:
                    print('time cap reached: stopped after %d batches (unfinished by design; the count above is what ran)' % (b + 1))
                    break
        print('done: box %s seed %d starts %d dead %d candidates %d  %.0f s' % (box, seed, nstart, ndead, ncand, time.time() - T0))
