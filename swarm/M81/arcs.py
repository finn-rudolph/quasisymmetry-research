"""M81 item 2: the real arcs of E_T(R) through the certified real points over h = 1 (numerical, float64).

Curve: M70's 11 x 11 kernel form (M79's etfast.ETFast; unknowns X = (e3_1, e3_2, e3_3, e4_2, e4_4, w0..w3, g, s) and h),
11 equations in Y = (X, h).  Continuation by local parameterisation: at each step the coordinate k in {g, s, h} with the
largest scaled tangent component is fixed by the plane k = const (M79's PlaneSys and Tracker.newton as corrector), so
turning points in h are passed (recorded) instead of ending the arc.  Predictor: tangent (null vector of [J_X | F_h])
times a step in the scaled norm max_i |v_i| / max(|Y_i|, 1); step control as M79's tracker (target first update 1e-4).
Along the arc, at every accepted point: the CORE10 stage-9 point with nr2 = -e3_3 - 2hs, ni2 = -e3_1 (Gauss-Newton on
core[0..4] from the previous point, c10f; if it fails, the exact elimination start c10.Core.start) and the five rows
core[8], core[5], core[9], core[6], core[17] in float64 (checked against the 400-bit values at the certified points:
log10 |f| / f_abs agrees to 0.01 down to 1e-14).  Normalised rows rho_i = row_i / f_abs_i; N = max_i |rho_i|.
Stops: D_ell left (g (g - 4h + 4s) changes sign), g or s or h changes sign (or |.| < 1e-7), |Y| > 1e8, step below 1e-12,
MAXSTEPS, return to the start point.  Crossings of h = 1 are polished and matched to the union's real points.
usage: arcs.py STARTS.json OUT.jsonl WORKERS MAXSTEPS [dell|out|all] [LIMIT]
  (STARTS.json: make_starts.py's output; env M81_TMP: the directory of M70's cores evencore_q.pkl, Ncore_q.pkl (default
  swarm/M79/scratch/tmp); M81_STOPDELL=0: do not stop at the D_ell boundary, record its crossings instead)
"""
import sys, os, json, time, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M79'))

S = PS = TR = CF = CX = U = REAL = None


STOPDELL = os.environ.get('M81_STOPDELL', '1') == '1'
ROWEVERY = int(os.environ.get('M81_ROWEVERY', '1'))       # CORE10 rows at every ROWEVERY-th accepted step
ELIMGAP = int(os.environ.get('M81_ELIMGAP', '1'))         # elimination restarts at most every ELIMGAP steps
FULLCONV = os.environ.get('M81_FULLCONV', '1') == '1'     # CORE10 Newton to the float64 floor at every sampled step
# (the local run of 16:07-17:05 had FULLCONV off: its rows below about 1e-11 of f_abs are not reliable, M81 result.md)


def init(starts):
    global S, PS, TR, CF, CX, U, REAL
    import warnings
    warnings.simplefilter('ignore')
    import etfast, trk, c10f, c10
    S = etfast.ETFast(os.environ.get('M81_TMP', os.path.join(ROOT, 'swarm', 'M79', 'scratch', 'tmp')))
    PS = etfast.PlaneSys(S)
    TR = trk.Tracker(PS)
    CF = c10f.CoreG()
    CX = c10.Core()
    st = json.load(open(starts))
    REAL = (np.array([r['index'] for r in st]), np.array([[float(r['X'][9]), float(r['X'][10])] for r in st]))


def wn(v, Y):
    return float(np.max(np.abs(v) / np.maximum(np.abs(Y), 1.0)))


def tangent(Y, A=None):
    """unit (scaled norm) tangent of the curve at Y (12, real): null vector of A = [J_X | F_h] (evaluated here unless
    given: the corrector's last Jacobian, at a point within the Newton tolerance of Y)"""
    if A is None:
        X = Y[:11]; h = Y[11]
        F, JX, Fh = S.F(X.astype(complex), h)
        A = np.zeros((11, 12)); A[:, :11] = JX.real; A[:, 11] = Fh.real
    c = np.maximum(np.abs(Y), 1.0)
    As = A * c[None, :]
    r = np.max(np.abs(As), axis=1); r[r == 0] = 1
    As = As / r[:, None]
    _, sv, Vt = np.linalg.svd(As)
    t = Vt[-1] * c
    t = t / wn(t, Y)
    return t, sv[-1] / sv[0], sv[-2] / sv[0]


def corrector(Yp, n, maxit=4):
    """Newton on F(X, h) = 0, n . (Y - Yp) = 0 (pseudo-arclength); M79's acceptance logic (trk.Tracker.newton)"""
    import trk
    o = TR.o
    Y = Yp.copy()
    d1 = None; prev = None; theta = 0.0
    for k in range(maxit):
        F, JX, Fh = S.F(Y[:11].astype(complex), Y[11])
        G = np.concatenate([F.real, [np.dot(n, Y - Yp)]])
        J = np.zeros((12, 12)); J[:11, :11] = JX.real; J[:11, 11] = Fh.real; J[11] = n
        A = J[:11]
        try:
            if k == 0:
                dY, cnd = trk.solve(J, -G, Y, cond=True)
                tol = min(max(o['tol0'], 2e-15 * cnd), o['tolcap'])
            else:
                dY = trk.solve(J, -G, Y)
        except np.linalg.LinAlgError:
            return False, Y, 1.0, 1.0, None
        nd = wn(dY, Y)
        Y = Y + dY
        if k == 0:
            d1 = nd
        else:
            if prev > 1e-12:
                theta = max(theta, nd / prev)
            if nd > tol and nd > o['thmax'] * prev:
                return False, Y, d1, theta, None
        if nd < tol:
            return True, Y, d1, theta, A
        prev = nd
    return False, Y, d1, theta, None


def plane(k, val):
    p = np.zeros(4, dtype=complex)
    p[{9: 1, 10: 2, 11: 0}[k]] = 1.0; p[3] = val
    return p


def dellv(Y):
    g, s, h = Y[9], Y[10], Y[11]
    return g * (g - 4 * h + 4 * s)


def core_at(Y, xprev, allow_elim=True):
    """CORE10 point and rows at the E_T point Y; returns x, rows [(v, fabs)], how"""
    e31, e33, g, s, h = Y[0], Y[2], Y[9], Y[10], Y[11]
    nr2, ni2 = -e33 - 2 * h * s, -e31
    prm = (h, g, s)
    how = 'cont'
    if xprev is not None:
        x0 = np.array(xprev, dtype=float); x0[2] = nr2; x0[4] = ni2
        x, res = CF.core_newton(x0, prm, its=4, tol=1e-13)
        if not (res < 1e-11):
            x, res = CF.core_newton(x, prm, its=8, tol=1e-15)
        elif FULLCONV:
            x, res = CF.core_newton(x, prm, its=3, tol=1e-16)   # to the float64 floor: rows below 1e-11 need it
        if res < 1e-11 and np.max(np.abs(x - x0) / np.maximum(np.abs(x0), 1.0)) > 0.5:
            res = 1.0          # a jump: recompute by elimination
    else:
        res = 1.0
    if not (res < 1e-11) and not allow_elim:
        return None, None, 'skip'
    if not (res < 1e-11):
        cands = CX.start(h, g, s, nr2, ni2)
        if not cands or cands[0][0] > 1e-9:
            return None, None, 'nostart'
        x, res = CF.core_newton(np.array(cands[0][1]), prm)
        how = 'elim'
        if not (res < 1e-11):
            return None, None, 'elimfail'
    return x, CF.rowvals(x, prm), how


def match_h1(Y):
    """polish at h = 1 and match to the union's real points by (g, s)"""
    Yp, res, nd = TR.polish(Y.astype(complex), plane(11, 1.0))
    Yp = Yp.real
    idx, GS = REAL
    d = np.max(np.abs(GS - Yp[[9, 10]][None, :]) / np.maximum(np.abs(GS), 1.0), axis=1)
    k = int(np.argmin(d))
    return int(idx[k]), float(d[k]), Yp, float(res)


def track(Y0, direction, maxsteps, x0, keep_every=25, stop_at=None, collect=None):
    o = TR.o
    Y = Y0.copy()
    t, _, _ = tangent(Y)
    t = t * direction
    ds = 0.01
    x = np.array(x0, dtype=float)
    d0 = dellv(Y)
    sg0 = np.sign([Y[9], Y[10], Y[11]])
    end = 'maxsteps'
    steps = 0
    arcl = 0.0
    keep = []; turns = []; cross = []; signch = []; dcross = []
    best = None; rowmin = [1.0] * 5
    prev = None
    nelim = nfail = 0
    last_elim = -10 ** 9
    hr = [1.0, 1.0]
    while steps < maxsteps:
        k = 12
        Yp = Y + ds * t
        cY = np.maximum(np.abs(Y), 1.0)
        ok, Yc, d1, theta, Alast = corrector(Yp, t / cY ** 2)
        if not (ok and d1 <= o['d1max'] and (theta <= o['thmax'] or d1 < 1e-8)) or not np.all(np.isfinite(Yc)):
            ds *= 0.5
            if ds < 1e-12:
                end = 'stepfail'
                break
            continue
        tn, smin, smin2 = tangent(Yc, Alast)
        if np.dot(tn / np.maximum(np.abs(Yc), 1), t / np.maximum(np.abs(Y), 1)) < 0:
            tn = -tn
        reason = None
        if np.sign(dellv(Yc)) != np.sign(d0):
            if STOPDELL:
                reason = 'dell_boundary'
            else:
                dcross.append(dict(step=steps, h=float(Yc[11]), g=float(Yc[9]), s=float(Yc[10]), into='+' if dellv(Yc) > 0 else '-'))
                d0 = dellv(Yc)
        if reason is not None:
            pass
        elif np.any(np.sign([Yc[9], Yc[10], Yc[11]]) != sg0) or min(abs(Yc[9]), abs(Yc[10]), abs(Yc[11])) < 1e-7:
            reason = 'gsh_zero'
        elif np.max(np.abs(Yc)) > 1e8 or abs(Yc[11]) > 1e3:
            reason = 'large'
        steps += 1
        arcl += ds
        if reason is not None:
            end = reason
            keep.append(dict(h=float(Yc[11]), g=float(Yc[9]), s=float(Yc[10]), dell=float(dellv(Yc)), stop=reason,
                             maxabs=float(np.max(np.abs(Yc)))))
            break
        if np.sign(tn[11]) != np.sign(t[11]):
            turns.append(dict(h=float(Yc[11]), g=float(Yc[9]), s=float(Yc[10])))
        if (Y[11] - 1) * (Yc[11] - 1) < 0:
            j, dist, Yp1, res1 = match_h1(Yc)
            cross.append(dict(index=j, dist=dist, step=steps, res=res1, g=float(Yp1[9]), s=float(Yp1[10]),
                              dell=float(dellv(Yp1))))
        hr = [min(hr[0], float(Yc[11])), max(hr[1], float(Yc[11]))]
        if steps % ROWEVERY == 0 or steps == 1:
            xr, rows, how = core_at(Yc, x, allow_elim=(steps - last_elim >= ELIMGAP))
            if how == 'elim':
                last_elim = steps
        else:
            xr, rows, how = None, None, 'notsampled'
        rec = dict(step=steps, h=float(Yc[11]), g=float(Yc[9]), s=float(Yc[10]), dell=float(dellv(Yc)), arcl=arcl,
                   th=float(tn[11]), smin=float(smin), maxabs=float(np.max(np.abs(Yc[:11]))))
        if xr is None:
            if how != 'notsampled':
                nfail += 1
            rec['core'] = how
        else:
            if how == 'elim':
                nelim += 1
            x = xr
            rho = [float(v / fa) for v, fa in rows]
            rec['rho'] = rho
            e31, e33, g, s, h = Yc[0], Yc[2], Yc[9], Yc[10], Yc[11]
            q = -2 * e33 - 4 * h * s
            rec['v'] = [float(q + 4 * h * s), float(-q + (g - 4 * h) * s)]
            N = max(abs(r) for r in rho)
            rec['N'] = N
            if best is None or N < best['N']:
                best = dict(rec)
            for i in range(5):
                rowmin[i] = min(rowmin[i], abs(rho[i]))
            if prev is not None and 'rho' in prev:   # prev = the last record with rows
                for i in range(5):
                    if np.sign(rho[i]) != np.sign(prev['rho'][i]):
                        oth = [j for j in range(5) if j != i]
                        signch.append(dict(row=i, step=steps, h=rec['h'], g=rec['g'], s=rec['s'],
                                           Nother=max(min(abs(rho[j]), abs(prev['rho'][j])) for j in oth),
                                           rho_prev=prev['rho'], rho=rho, dell=rec['dell'], v=rec['v']))
        if steps % keep_every == 0:
            keep.append(rec)
        if collect is not None:
            collect.append((steps, Yc.copy()))
        if stop_at is not None and steps == stop_at:
            return dict(Y=Yc.copy(), x=x.copy(), rec=rec)
        if 'rho' in rec:
            prev = rec
        if steps > 20 and wn(Yc - Y0, Y0) < 1e-6:
            end = 'closed'
            break
        Y, t = Yc, tn
        fac = 2.0 if d1 <= 0 else min(2.0, 0.9 * (o['target'] / max(d1, 1e-300)) ** 0.25)
        ds = min(ds * max(fac, 0.5), 0.05)
    return dict(end=end, steps=steps, arcl=arcl, hrange=hr, best=best, rowmin=rowmin, turns=turns, cross=cross,
                signch=signch, keep=keep, nelim=nelim, nfail=nfail, last=prev, dcross=dcross)


def work(args):
    o, maxsteps = args
    t0 = time.time()
    i = o['index']
    X = np.array([float(v) for v in o['X']])
    Y0 = np.concatenate([X, [1.0]])
    Y0c, res, nd = TR.polish(Y0.astype(complex), plane(11, 1.0))
    Y0 = Y0c.real
    x0 = [float(v) for v in o['x25']]
    out = dict(index=i, dell0=o['dell'])
    for dname, dirn in (('plus', 1), ('minus', -1)):
        try:
            out[dname] = track(Y0, dirn, maxsteps, x0)
        except Exception as ex:
            import traceback
            out[dname] = dict(end='error ' + repr(ex) + traceback.format_exc()[-300:], steps=0)
    out['time'] = time.time() - t0
    return out


def main():
    pp, outp, workers, maxsteps = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    which = sys.argv[5] if len(sys.argv) > 5 else 'dell'
    limit = int(sys.argv[6]) if len(sys.argv) > 6 else None
    recs = json.load(open(pp))
    recs = [r for r in recs if which == 'all' or (which == 'dell' and r['dell'] == '+') or (which == 'out' and r['dell'] == '-')]
    if limit:
        recs = recs[:limit]
    done = set()
    if os.path.exists(outp):
        for line in open(outp):
            done.add(json.loads(line)['index'])
    todo = [r for r in recs if r['index'] not in done]
    if os.environ.get('M81_SHUFFLE', '0') == '1':
        np.random.default_rng(81).shuffle(todo)
    print('# arcs.py %s: %d start points (%s), %d done, %d to do; %d workers, MAXSTEPS %d; %s' % (
        pp, len(recs), which, len(done), len(todo), workers, maxsteps, time.strftime('%Y-%m-%d %H:%M')), flush=True)
    from concurrent.futures import ProcessPoolExecutor, FIRST_COMPLETED, wait
    covered = {}
    if os.path.exists(outp):
        for line in open(outp):
            r = json.loads(line)
            for dn in ('plus', 'minus'):
                for c in r.get(dn, {}).get('cross', []):
                    if c['dist'] < 1e-6:
                        covered.setdefault(c['index'], r['index'])
    t0 = time.time(); k = 0; skipped = 0
    queue = list(todo)
    with open(outp, 'a') as fo, ProcessPoolExecutor(max_workers=workers, initializer=init, initargs=(pp,)) as ex:
        running = set()
        while queue or running:
            while queue and len(running) < workers:
                r = queue.pop(0)
                if r['index'] in covered:
                    fo.write(json.dumps(dict(index=r['index'], dell0=r['dell'], covered_by=covered[r['index']])) + '\n')
                    fo.flush(); skipped += 1
                    continue
                running.add(ex.submit(work, (r, maxsteps)))
            if not running:
                break
            dn_, running = wait(running, return_when=FIRST_COMPLETED)
            for f in dn_:
                o = f.result()
                for dn in ('plus', 'minus'):
                    for c in o.get(dn, {}).get('cross', []):
                        if c['dist'] < 1e-6 and c['index'] != o['index']:
                            covered.setdefault(c['index'], o['index'])
                fo.write(json.dumps(o) + '\n'); fo.flush()
                k += 1
                if k % 20 == 0:
                    print('  %d tracked, %d skipped as covered (%.0f s)' % (k, skipped, time.time() - t0), flush=True)
    print('# finished %d in %.0f s' % (k, time.time() - t0), flush=True)


if __name__ == '__main__':
    main()
