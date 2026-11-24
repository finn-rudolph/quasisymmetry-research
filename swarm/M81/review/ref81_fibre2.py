"""Referee of M81: the real fibre of CORE10's stage-9 core at each target of ref81_check.py, second pass (replaces
ref81_fibre.py's numbers): every msolve real fibre point (the .ms.out files of ref81_check.py) continued to the
target midpoint parameters by float64 (ref81_core.track) with the end point polished in arb at 256 bits; where float64
fails and the start lies within scaled distance 10 of (q/2, -r/2) in (nr2, ni2), by ref81_core.track_robust (arb, a
fixed grid with halving, no contraction test); paths that start further away and fail in float64 are counted as
'far' (they would have to move by more than 10 in (nr2, ni2) for a parameter change of at most 5e-3).  Then the
distinct real limits by their distance to (q/2, -r/2).  Numerical (continuation not certified).
usage: ref81_fibre2.py CHECK.jsonl WORKDIR OUT.jsonl WORKERS JOBS.json"""
import sys, os, json, time
from fractions import Fraction
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
G = {}


def init(jobs):
    import ref81_core as RC
    raw = RC.RF.load_core()
    G['B'] = RC.Ball(raw); G['F'] = RC.F64(raw, range(5))
    G['X'] = {j['tag']: (j.get('m81') or {}).get('x25') for j in json.load(open(jobs))}


def work(args):
    rec, wd = args
    import ref81_core as RC
    from flint import fmpq, arb
    t0 = time.time()
    o = dict(tag=rec['tag'])
    try:
        par = [Fraction(v) for v in rec['msolve']['par']]
        name = 'm65_fib_%s_%s_%s.ms.out' % tuple(str(p).replace('/', 'o').replace('-', 'm') for p in par)
        boxes = RC.RF.parse_boxes(open(os.path.join(wd, name)).read())
        q2, mr2 = rec['q2'], rec['mr2']
        dq = lambda x: max(abs(x[2] - q2) / max(abs(q2), 1), abs(x[4] - mr2) / max(abs(mr2), 1))
        gF, sF = Fraction(rec['g']), Fraction(rec['s'])
        p0 = [fmpq(p.numerator, p.denominator) for p in par]
        p1 = [fmpq(1), fmpq(gF.numerator, gF.denominator), fmpq(sF.numerator, sF.denominator)]
        lims, nrob, lost, far = [], 0, [], []
        for bx in boxes:
            m = [(lo + hi) / 2 for lo, hi in bx]
            xs = [float(v) for v in m]
            x1 = RC.track(G['F'], xs, [float(v) for v in par], [1.0, float(gF), float(sF)])
            if x1 is not None:
                xb, lastb = G['B'].newton([arb(float(v)) for v in x1], [arb(v) for v in p1], 256, its=20)
                x1 = xb if lastb < 2.0 ** -150 else None
            if x1 is None:
                if dq(xs) > 10:
                    far.append(dq(xs)); continue
                nrob += 1
                x1 = RC.track_robust(G['B'], [fmpq(v.numerator, v.denominator) for v in m], p0, p1)
                if x1 is None:
                    lost.append(dq(xs)); continue
            lims.append([float(v.mid()) for v in x1])
        L = np.array(lims)
        seps = [min([np.max(np.abs(L[i] - L[j]) / np.maximum(np.abs(L[j]), 1.0)) for j in range(i)] or [np.inf]) for i in range(len(L))]
        nd = sum(1 for v in seps if v > 1e-10)
        d = sorted(dq(x) for x in lims)
        o.update(nreal=len(boxes), nlims=len(lims), ndistinct=nd, min_sep=float(min(seps[1:] or [np.inf])), nrobust=nrob,
                 lost_near=sorted(lost), far=len(far), match_dists=[float(v) for v in d[:3]],
                 nmatch=sum(1 for v in d if v < 1e-10))
        xa = G['X'].get(rec['tag'])
        if xa and len(L):
            xa = np.array([float(v) for v in xa])
            dd = np.max(np.abs(L - xa) / np.maximum(np.abs(xa), 1.0), axis=1)
            k = int(np.argmin(dd))
            o['nearest_to_m81_x25'] = float(dd[k]); o['nearest_is_match'] = bool(dq(L[k]) < 1e-10)
    except Exception as ex:
        import traceback
        o['error'] = repr(ex) + traceback.format_exc()[-400:]
    o['time'] = time.time() - t0
    return o


def main():
    recs = [json.loads(l) for l in open(sys.argv[1])]
    recs = [r for r in recs if r.get('msolve')]
    wd, outp, workers, jobs = sys.argv[2], sys.argv[3], int(sys.argv[4]), sys.argv[5]
    done = {json.loads(l)['tag'] for l in open(outp)} if os.path.exists(outp) else set()
    todo = [(r, wd) for r in recs if r['tag'] not in done]
    print('# ref81_fibre2: %d records, %d to do; %s' % (len(recs), len(todo), time.strftime('%Y-%m-%d %H:%M')), flush=True)
    from concurrent.futures import ProcessPoolExecutor
    with open(outp, 'a') as fo, ProcessPoolExecutor(max_workers=workers, initializer=init, initargs=(jobs,)) as ex:
        for o in ex.map(work, todo):
            fo.write(json.dumps(o) + '\n'); fo.flush()
            print('  %s' % o, flush=True)


if __name__ == '__main__':
    main()
