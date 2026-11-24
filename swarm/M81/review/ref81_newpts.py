"""Referee of M81: the 110 new real points of E_T over h = 1 (M81 result.md Sec. 3, newpts_args.txt).

Per crossing (start index, direction, step, g, s of newpts_args.txt):
1. a start: M81's arc re-tracked from its certified start (arcs.track, as refine.py; M81_ROWEVERY=1000000 so that no
   rows are computed) and polished on h = 1 (M79's kernel form).  This only produces a starting point;
2. the E_T certificate in the M79 referee's engine (ref81_check.et_cert: Krawczyk on 'ET' at h = 1, 400 bits, box
   2^-120; real; g s != 0; D_ell sign; det C_{J,I} != 0 on the box);
3. CORE10: M81's elimination (c10.Core.start) only lists candidates; each is continued by my float64 Newton on
   core[0..4] at the target; the distinct limits that keep (nr2, ni2) = (q/2, -r/2) are counted (expect one); that
   point: Newton at 400 bits (FastPoly), my parametric Krawczyk, the five rows on X x P.
Output: one JSON line per crossing with X (the kernel-form start, for ref81_check.py) and the results.
usage: ref81_newpts.py ARGS.txt OUT.jsonl WORKERS [K]   (K: only the K-th, 2K-th, ... lines; default all)
ARGS lines: start direction step h g s; h = 1.0: the crossing of h = 1 (certified at h = 1); otherwise an arc point
certified at refine.py's dyadic h* (the tracked point's h rounded to 2^-40).
env REF81_PREC, REF81_RHO: precision and E_T box (default 400 bits, 2^-120; 1000, 300 near g = s = 0, as M81).
"""
import sys, os, json, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, HERE)
os.environ['M81_ROWEVERY'] = '1000000'
PREC = int(os.environ.get('REF81_PREC', '400'))
RHO = int(os.environ.get('REF81_RHO', '120'))


def init():
    import ref81_check as RCK
    RCK.init(os.environ.get('REF81_WORK', '/tmp'))
    sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M81'))
    import arcs
    arcs.init(os.path.join(ROOT, 'swarm', 'M81', 'starts.json'))
    RCK.G['starts'] = {r['index']: r for r in json.load(open(os.path.join(ROOT, 'swarm', 'M81', 'starts.json')))}


def work(a):
    import ref81_check as RCK
    import ref81_core as RC
    import arcs
    import flint
    from flint import arb
    t0 = time.time()
    idx, dn, K = int(a[0]), a[1], int(a[2])
    tgt = np.array([float(a[3]), float(a[4]), float(a[5])])
    o = dict(tag='n%d%s%d' % (idx, dn[0], K), index=idx, direction=dn, step=K, g_arg=tgt[1], s_arg=tgt[2])
    try:
        st = RCK.G['starts'][idx]
        X0 = np.array([float(v) for v in st['X']])
        Y0, res, nd = arcs.TR.polish(np.concatenate([X0, [1.0]]).astype(complex), arcs.plane(11, 1.0))
        col = []
        arcs.track(Y0.real, 1 if dn == 'plus' else -1, K + 300, [float(v) for v in st['x25']], collect=col)
        dist = [np.max(np.abs(Yk[[11, 9, 10]] - tgt) / np.maximum(np.abs(tgt), 1.0)) for _, Yk in col]
        kb = int(np.argmin(dist))
        hs = 1.0 if tgt[0] == 1.0 else round(col[kb][1][11] * 2 ** 40) / 2 ** 40     # refine.py's dyadic h*
        Yp, res, nd = arcs.TR.polish(col[kb][1].astype(complex), arcs.plane(11, hs))
        X = Yp.real[:11]
        o['h'] = hs
        o['X'] = [float(v) for v in X]
        o['track_dist'] = float(dist[kb])
        e, b = RCK.et_cert(X.astype(complex), hs, prec=PREC, rho=RHO)
        o.update(e)
        flint.ctx.prec = PREC
        gm, sm = float(b['g'].mid()), float(b['s'].mid())
        q2, mr2 = float(b['q2'].mid()), float(b['mr2'].mid())
        o.update(g=gm, s=sm, q2=q2, mr2=mr2, g40=b['g'].mid().str(40, radius=False), s40=b['s'].mid().str(40, radius=False))
        if not o['et_pass']:
            return o
        sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M81'))
        import c10
        if 'C10' not in RCK.G:
            RCK.G['C10'] = c10.Core()
        cands = RCK.G['C10'].start(hs, gm, sm, q2, mr2)
        f = RCK.G['f']
        f.at(hs, gm, sm)
        lims, keep = [], []
        B = RCK.G['B']
        nball = 0
        pm = [arb(hs), arb(b['g'].mid()), arb(b['s'].mid())]
        for rc, xc in cands:
            if rc > 1e-6:            # not a fibre point with these (nr2, ni2): the elimination solves core[0, 2, 3] only
                continue
            # Newton in arb at 256 bits (float64 stalls at 1e-8..1e-7 on ill-conditioned points); float64 first if needed
            xb, lastb = B.newton([arb(v) for v in xc], pm, 256, its=30)
            if not (lastb < 2.0 ** -150):
                x1, okc, r1 = RC.newton64(f, xc, its=30, tol=1e-13)
                if not okc:
                    continue
                xb, lastb = B.newton([arb(v) for v in x1], pm, 256, its=30)
                if not (lastb < 2.0 ** -150):
                    continue
                nball += 1
            x1 = np.array([float(v.mid()) for v in xb])
            if any(np.max(np.abs(x1 - y) / np.maximum(np.abs(y), 1.0)) < 1e-10 for y in lims):
                continue
            lims.append(x1)
            dq = max(abs(x1[2] - q2) / max(abs(q2), 1), abs(x1[4] - mr2) / max(abs(mr2), 1))
            if dq < 1e-12:
                keep.append(x1)
        o['elim'] = dict(ncand=len(cands), nlims=len(lims), nkeep=len(keep), nball=nball)
        if len(keep) != 1:
            o['error'] = 'elimination: %d distinct fibre points keep (nr2, ni2)' % len(keep)
            if not keep:
                return o
        P = [arb(hs), b['g'], b['s']]
        xn, last = B.newton([arb(v) for v in keep[0]], [arb(hs), arb(b['g'].mid()), arb(b['s'].mid())], PREC)
        for rho in [RHO - 10 * k for k in range(1, 8)]:
            ok, worst, XX = B.krawczyk(xn, P, rho, PREC)
            if ok:
                break
        o['c10_krawczyk'] = bool(ok); o['c10_rho'] = rho
        o['overlap'] = bool(XX[2].overlaps(b['q2']) and XX[4].overlaps(b['mr2']))
        rows = B.rows(XX, P, PREC)
        o['rows'] = rows
        o['signs'] = ''.join(r[1] for r in rows)
        o['ncert'] = sum(1 for r in rows if r[1] != '0')
        o['excluded'] = bool(o['c10_krawczyk'] and o['overlap'] and o['ncert'] >= 1)
    except Exception as ex:
        import traceback
        o['error'] = repr(ex) + traceback.format_exc()[-600:]
    o['time'] = time.time() - t0
    return o


def main():
    A = [l.split() for l in open(sys.argv[1]) if l.strip()]
    outp, workers = sys.argv[2], int(sys.argv[3])
    k = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    A = A[k - 1::k]
    done = set()
    if os.path.exists(outp):
        done = {json.loads(l)['tag'] for l in open(outp)}
    todo = [a for a in A if 'n%d%s%d' % (int(a[0]), a[1][0], int(a[2])) not in done]
    print('# ref81_newpts %s: %d crossings, %d to do; %d workers; %s' % (sys.argv[1], len(A), len(todo), workers,
          time.strftime('%Y-%m-%d %H:%M')), flush=True)
    from concurrent.futures import ProcessPoolExecutor
    t0 = time.time()
    with open(outp, 'a') as fo, ProcessPoolExecutor(max_workers=workers, initializer=init) as ex:
        for o in ex.map(work, todo):
            fo.write(json.dumps(o) + '\n'); fo.flush()
            print('  %s: %s %.0f s' % (o['tag'], {k_: o.get(k_) for k_ in ('et_pass', 'dell', 'detCJI_excl0', 'signs', 'elim', 'error')}, o.get('time', 0)), flush=True)
    print('# finished in %.0f s' % (time.time() - t0), flush=True)


if __name__ == '__main__':
    main()
