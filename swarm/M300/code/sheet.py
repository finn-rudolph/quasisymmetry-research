"""M300: search for real points of V_sigma (chart k = 1) sheet by sheet.  Engine A, float64, complex-step Jacobians.

Unknowns w = (gam, bet, rho, hF, hFF, omF, lFF, lGG).  The conditions xi_2m(w) = 0 have geometrically decaying
strength: at the conic the row-scaled Jacobian has six singular values >= 2e-4 and two of 1e-7.  So:
  1. LAND on the sheet S = {xi_2 = ... = xi_12 = 0} (6 equations, 8 unknowns; a 2-dimensional set through every
     start that converges): minimal-norm Gauss-Newton.
  2. FOLLOW the sheet to a zero of the two soft equations xi_14, xi_16: the Newton step of the square system
     (xi_2..xi_16) at a sheet point, its component in the tangent plane of S capped at `delta` (relative), then a
     chord corrector back onto S with the tangent coordinates held fixed.
  3. CHECK the equations not used: d_m = |xi_2m| / |grad xi_2m| for m = 9, 10, 11.  A point of V_sigma has d_m at
     rounding level; a point of V_sigma(16) that is no solution has d_m of the size of the next soft level.
All rows carry the Killing deflation (1 + 1/|KC|^2).

Usage: swarm/sw run M300 swarm/M300/code/sheet.py basin <conic> <eps> <ntry> [seed]
       swarm/sw run M300 swarm/M300/code/sheet.py scan <box> <seed> <nbatch> <batchsize> <out.jsonl> [seconds]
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

H = 1e-25
MS, MQ, MC = 6, 8, 11
BOXES = {
    'A': ([-1, -1, -1, -3, -8, -8, -8, -8], [1, 1, 1, 0, 8, 8, 8, 8]),
    'B': ([-0.3, -0.3, -0.3, -1, -3, -6, -6, -8], [0.3, 0.3, 0.3, 0, 3, 6, 6, 8]),
    'N': ([-0.1, -0.1, -0.05, -0.3, -1.5, 2, -6, -1], [0, 0, 0.05, 0, 0, 6, -2, 1]),      # around the conic
}


def to_k1(z):
    k = z[0]
    return np.array([z[1]/k**2, z[2]/k, z[3]/k**2, z[4]/k**2, z[5]/k**2, z[6], z[7], z[8]*k**2], float)


def F(w, M, deflate=True):
    with np.errstate(all='ignore'):
        z = np.concatenate([np.ones((w.shape[0], 1)), w], axis=1)
        r, kc, xi = eng.resid_np(z, M)
        kn2 = np.sum(kc**2, axis=1)
        if deflate:
            r = r * (1 + 1 / kn2)[:, None]
    return r, np.sqrt(np.abs(kn2))


def FJ(w, M, deflate=True):
    """residual (B, M), Jacobian (B, M, 8), |KC| from one complex batch"""
    B, n = w.shape
    Wc = np.repeat(w, n, axis=0).astype(complex)
    idx = np.arange(B * n)
    Wc[idx, idx % n] += 1j * H
    r, kn = F(Wc, M, deflate)
    r = r.reshape(B, n, M)
    return r[:, 0, :].real.copy(), (r.imag / H).transpose(0, 2, 1).copy(), kn.reshape(B, n)[:, 0]


def scaled(w, r, J):
    C = np.abs(w) + 0.02
    D = 1 / np.maximum(np.sqrt(np.sum(J**2, axis=2)), 1e-300)
    return D[:, :, None] * J * C[:, None, :], D * r, C, D


def land(w0, iters=20, tol=1e-10):
    """minimal-norm Gauss-Newton onto S.  Returns w, on (bool)."""
    w = np.array(w0, float)
    B = len(w)
    on = np.zeros(B, bool)
    dead = np.zeros(B, bool)
    for it in range(iters):
        act = np.where(~on & ~dead)[0]
        if len(act) == 0:
            break
        r, J, kn = FJ(w[act], MS)
        fin = np.all(np.isfinite(r), axis=1) & np.all(np.isfinite(J.reshape(len(act), -1)), axis=1)
        J[~fin] = 1.0
        r[~fin] = 1.0
        A, rs, C, D = scaled(w[act], r, J)
        nr = np.sqrt(np.sum(rs**2, axis=1))
        U, s, Vt = np.linalg.svd(A, full_matrices=False)
        d = -np.einsum('bji,bj->bi', Vt, np.einsum('bij,bi->bj', U, rs) / np.maximum(s, 1e-12 * s[:, :1]))
        d = d / np.maximum(1.0, np.max(np.abs(d), axis=1) / 0.3)[:, None]
        dead[act[~fin]] = True
        good = fin & (nr < tol)
        on[act[good]] = True
        mv = fin & ~good
        w[act[mv]] += (C * d)[mv]
        dead[act[np.any(np.abs(w[act]) > 80, axis=1)]] = True
    return w, on


def follow(w0, maxouter=30, delta0=0.1, verbose=False):
    """Newton along the sheet.  Returns w, status (1 converged to a point of V_sigma(16), -1 lost the sheet,
    -2 not converged), number of outer steps."""
    w = np.array(w0, float)
    B = len(w)
    status = np.zeros(B, int)
    delta = np.full(B, delta0)
    nout = np.zeros(B, int)
    for outer in range(maxouter):
        act = np.where(status == 0)[0]
        if len(act) == 0:
            break
        wa = w[act]
        r, J, kn = FJ(wa, MQ)
        fin = np.all(np.isfinite(r), axis=1) & np.all(np.isfinite(J.reshape(len(act), -1)), axis=1)
        J[~fin] = np.eye(MQ)
        r[~fin] = 1.0
        A, rs, C, D = scaled(wa, r, J)
        U, s, Vt = np.linalg.svd(A[:, :MS, :], full_matrices=True)
        T = Vt[:, MS:, :].transpose(0, 2, 1)                      # (b, 8, 2) tangent basis of S
        sa = np.linalg.svd(A, compute_uv=False)
        sing = sa[:, -1] < 1e-13 * sa[:, 0]
        A[sing] = np.eye(8)
        dfull = -np.linalg.solve(A, rs[:, :, None])[:, :, 0]
        sig = np.einsum('bij,bi->bj', T, dfull)
        nu = dfull - np.einsum('bij,bj->bi', T, sig)
        ns = np.sqrt(np.sum(sig**2, axis=1))
        stiff = np.sqrt(np.sum(rs[:, :MS]**2, axis=1))
        conv = fin & ~sing & (np.max(np.abs(dfull), axis=1) < 1e-7) & (stiff < 1e-8)
        w[act[conv]] += (C * dfull)[conv]
        status[act[conv]] = 1
        status[act[~fin | sing]] = -1
        todo = np.where(fin & ~sing & ~conv)[0]
        if verbose:
            print('  outer %2d: active %d, converged %d, median |sigma| %.2e, median soft residual %.2e, median stiff %.1e'
                  % (outer, len(act), (status == 1).sum(), np.median(ns), np.median(np.sqrt(np.sum(rs[:, MS:]**2, axis=1))), np.median(stiff)), flush=True)
        if len(todo) == 0:
            continue
        # predictor (tangent part capped) and chord corrector, with retries at smaller caps
        Mx = np.concatenate([A[todo][:, :MS, :], T[todo].transpose(0, 2, 1)], axis=1)
        Minv = np.linalg.inv(Mx)
        pend = np.arange(len(todo))
        for attempt in range(4):
            if len(pend) == 0:
                break
            t = todo[pend]
            g = act[t]
            fac = np.minimum(1.0, delta[g] / np.maximum(ns[t], 1e-300))
            step = nu[t] + np.einsum('bij,bj->bi', T[t], sig[t] * fac[:, None])
            wpred = wa[t] + C[t] * step
            wt = wpred.copy()
            for ci in range(6):
                rr, _ = F(wt, MS)
                rr = np.where(np.isfinite(rr), rr, 1e6)
                rhs = np.concatenate([-D[t][:, :MS] * rr, -np.einsum('bij,bi->bj', T[t], (wt - wpred) / C[t])], axis=1)
                wt = wt + C[t] * np.einsum('bij,bj->bi', Minv[pend], rhs)
            rr, _ = F(wt, MS)
            res = np.sqrt(np.sum((D[t][:, :MS] * np.where(np.isfinite(rr), rr, 1e6))**2, axis=1))
            ok = res < 1e-9
            w[g[ok]] = wt[ok]
            nout[g[ok]] += 1
            delta[g[ok]] = np.minimum(delta[g[ok]] * 1.5, 0.3)
            delta[g[~ok]] *= 0.3
            pend = pend[~ok]
        status[act[todo[pend]]] = -1
    status[status == 0] = -2
    return w, status, nout


def checks(w):
    r, J, kn = FJ(w, MC, deflate=False)
    gn = np.sqrt(np.sum(J**2, axis=2))
    return np.abs(r) / np.maximum(gn, 1e-300), kn


def solve(W0, verbose=False):
    w, on = land(W0)
    status = np.full(len(w), -3)                    # -3: did not land
    nout = np.zeros(len(w), int)
    if on.any():
        w2, st, no = follow(w[on], verbose=verbose)
        ix = np.where(on)[0]
        w[ix], status[ix], nout[ix] = w2, st, no
    return w, status, nout


if __name__ == '__main__':
    mode = sys.argv[1]
    T0 = time.time()
    np.set_printoptions(linewidth=160)
    if mode == 'basin':
        import pts
        eps, ntry = float(sys.argv[3]), int(sys.argv[4])
        seed = int(sys.argv[5]) if len(sys.argv) > 5 else 0
        w0 = to_k1([float(v) for v in pts.conic()[0]])
        rng = np.random.default_rng(seed)
        W = w0[None] * (1 + eps * rng.normal(size=(ntry, 8)))
        w, st, nout = solve(W, verbose=True)
        dist = np.max(np.abs(w / w0[None] - 1), axis=1)
        d = np.full((ntry, MC), np.nan)
        cv = st == 1
        if cv.any():
            d[cv], _ = checks(w[cv])
        back = cv & (dist < 1e-4)
        print('conic, relative perturbation %g of all 8 unknowns: %d starts; landed on a sheet %d; converged to a point of V_sigma(16) %d; '
              'of these the conic (relative distance < 1e-4) %d   (%.0f s)' % (eps, ntry, (st != -3).sum(), cv.sum(), back.sum(), time.time() - T0))
        for i in np.argsort(dist):
            print('   status %2d  outer steps %2d  distance to the conic %.2e  d_9..d_11 %s' % (st[i], nout[i], dist[i], np.array2string(d[i, 8:], precision=1)))
    elif mode == 'scan':
        box, seed, nb, bs, outf = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
        tmax = float(sys.argv[7]) if len(sys.argv) > 7 else 1e9
        lo, hi = (np.array(v, float) for v in BOXES[box])
        rng = np.random.default_rng(seed)
        tot = {'starts': 0, 'not landed': 0, 'lost the sheet': 0, 'not converged': 0, 'V16 points': 0, 'checks < 1e-10': 0}
        with open(outf, 'a') as fh:
            for b in range(nb):
                W0 = lo + (hi - lo) * rng.random((bs, 8))
                w, st, nout = solve(W0)
                tot['starts'] += bs
                tot['not landed'] += int((st == -3).sum())
                tot['lost the sheet'] += int((st == -1).sum())
                tot['not converged'] += int((st == -2).sum())
                cv = np.where(st == 1)[0]
                if len(cv):
                    d, kn = checks(w[cv])
                    for i, j in enumerate(cv):
                        if not np.all(np.isfinite(d[i])):
                            continue
                        tot['V16 points'] += 1
                        good = bool(np.max(d[i, 8:]) < 1e-10)
                        tot['checks < 1e-10'] += good
                        fh.write(json.dumps(dict(box=box, seed=seed, batch=b, w=w[j].tolist(), start=W0[j].tolist(), kc=float(kn[i]),
                                                 d=d[i].tolist(), nout=int(nout[j]), good=good)) + '\n')
                fh.flush()
                print('box %s seed %d batch %d: %s  (%.0f s)' % (box, seed, b + 1, tot, time.time() - T0), flush=True)
                if time.time() - T0 > tmax:
                    print('time cap reached after %d batches; the counts above are what ran' % (b + 1))
                    break
        print('done: box %s seed %d %s  %.0f s' % (box, seed, tot, time.time() - T0))
