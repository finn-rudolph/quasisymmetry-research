"""Referee of M81: the complete real fibre of CORE10's stage-9 core at each target of ref81_check.py, followed in arb.

ref81_check.py continued msolve's real fibre points to the target in float64, which fails on paths with huge
coordinates or condition (up to 1e35): there the uniqueness of the (nr2, ni2) match was shown only among the paths
float64 could follow.  This script re-reads msolve's isolating boxes (the .ms.out files ref81_check.py left in the
work directory) and continues EVERY real fibre point from the rational point to the target midpoint parameters
(float64 continuation with the end point polished in arb at 256 bits; where float64 fails, the whole path in arb at
256 bits, ref81_core.track_ball), then lists the distinct real limits by their distance to (q/2, -r/2) in
(nr2, ni2); for a path that fails, the distance of its start (at the rational point) to the target's (nr2, ni2).
Numerical (continuation not certified; the end points are Newton limits at 256 bits).
usage: ref81_fibre.py CHECK.jsonl WORKDIR OUT.jsonl WORKERS [JOBS.json]   (JOBS: for M81's x25)"""
import sys, os, json, time
from fractions import Fraction
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
B = None
F64 = None
M81X = {}


def init(jobs=None):
    global B, F64
    if jobs:
        M81X.update({j['tag']: (j.get('m81') or {}).get('x25') for j in json.load(open(jobs))})
    import ref81_core as RC
    raw = RC.RF.load_core()
    B = RC.Ball(raw)
    F64 = RC.F64(raw, range(5))


def work(args):
    rec, wd = args
    import ref81_core as RC
    from flint import fmpq, arb
    import flint
    t0 = time.time()
    o = dict(tag=rec['tag'])
    try:
        par = [Fraction(v) for v in rec['msolve']['par']]
        name = 'm65_fib_%s_%s_%s.ms.out' % tuple(str(p).replace('/', 'o').replace('-', 'm') for p in par)
        boxes = RC.RF.parse_boxes(open(os.path.join(wd, name)).read())
        p0 = [fmpq(p.numerator, p.denominator) for p in par]
        gF, sF = Fraction(rec['g']), Fraction(rec['s'])            # the float64 midpoints (exact dyadics)
        p1 = [fmpq(1), fmpq(gF.numerator, gF.denominator), fmpq(sF.numerator, sF.denominator)]
        lims, nfail, fails, nball = [], 0, [], 0
        for bx in boxes:
            x0 = [fmpq(((lo + hi) / 2).numerator, ((lo + hi) / 2).denominator) for lo, hi in bx]
            x1 = RC.track(F64, [float(v) for v in x0], [float(v) for v in par], [1.0, float(gF), float(sF)])
            if x1 is not None:       # float64 path found: polish its end point in arb (256 bits)
                xb, lastb = B.newton([arb(float(v)) for v in x1], [arb(v) for v in p1], 256, its=20)
                x1 = xb if lastb < 2.0 ** -150 else None
            if x1 is None:
                x1 = RC.track_ball(B, x0, p0, p1)
                nball += 1
            if x1 is None:
                nfail += 1
                xs = [float(v) for v in x0]
                fails.append(float(max(abs(xs[2] - rec['q2']) / max(abs(rec['q2']), 1), abs(xs[4] - rec['mr2']) / max(abs(rec['mr2']), 1))))
                continue
            lims.append([float(v.mid()) for v in x1])
        L = np.array(lims)
        nd = 0; dist_lims = []
        for i in range(len(L)):
            dmin = min([np.max(np.abs(L[i] - L[j]) / np.maximum(np.abs(L[j]), 1.0)) for j in range(i)] or [np.inf])
            dist_lims.append(dmin)
            if dmin > 1e-10:
                nd += 1
        q2, mr2 = rec['q2'], rec['mr2']
        dq = sorted(max(abs(x[2] - q2) / max(abs(q2), 1), abs(x[4] - mr2) / max(abs(mr2), 1)) for x in lims)
        o.update(nreal=len(boxes), nfail=nfail, nball=nball, ndistinct=nd, min_sep=float(min(dist_lims[1:] or [np.inf])),
                 match_dists=[float(v) for v in dq[:3]], nmatch=sum(1 for v in dq if v < 1e-10),
                 fail_start_dists=sorted(fails))
        for key, xs in (('check', rec.get('x25')), ('m81', M81X.get(rec['tag']))):
            if xs and len(L):
                xa = np.array([float(v) for v in xs])
                dd = np.max(np.abs(L - xa) / np.maximum(np.abs(xa), 1.0), axis=1)
                k = int(np.argmin(dd))
                o['nearest_to_%s_x25' % key] = float(dd[k])
                o['nearest_to_%s_is_match' % key] = bool(max(abs(L[k][2] - q2) / max(abs(q2), 1), abs(L[k][4] - mr2) / max(abs(mr2), 1)) < 1e-10)
    except Exception as ex:
        import traceback
        o['error'] = repr(ex) + traceback.format_exc()[-400:]
    o['time'] = time.time() - t0
    return o


def main():
    recs = [json.loads(l) for l in open(sys.argv[1])]
    recs = [r for r in recs if r.get('msolve')]
    wd, outp, workers = sys.argv[2], sys.argv[3], int(sys.argv[4])
    done = {json.loads(l)['tag'] for l in open(outp)} if os.path.exists(outp) else set()
    todo = [(r, wd) for r in recs if r['tag'] not in done]
    print('# ref81_fibre: %d records, %d to do; %s' % (len(recs), len(todo), time.strftime('%Y-%m-%d %H:%M')), flush=True)
    from concurrent.futures import ProcessPoolExecutor
    with open(outp, 'a') as fo, ProcessPoolExecutor(max_workers=workers, initializer=init, initargs=(sys.argv[5] if len(sys.argv) > 5 else None,)) as ex:
        for o in ex.map(work, todo):
            fo.write(json.dumps(o) + '\n'); fo.flush()
            print('  %s' % o, flush=True)


if __name__ == '__main__':
    main()
