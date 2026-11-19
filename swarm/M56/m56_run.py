"""M56 driver: track many branches of one segment in parallel (4 workers).
usage: m56_run.py SEGNAME h0 g0 s0 dh dg ds START_JSON T_START [WALL_PER_BRANCH] [MAXBRANCHES]
Branches are processed in the order of increasing size of the jet.  Output: runs/track_<SEGNAME>.jsonl (full
records) and runs/track_<SEGNAME>.txt (one line per branch)."""
import sys, os, json, time
from fractions import Fraction
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import m56_track as T

G = {}


def init(base, dirv):
    G['QM'] = QM = T.QModel()
    G['seg'] = T.Segment(QM, base, dirv)


def work(job):
    k, x, tstart, wall = job
    QM, seg = G['QM'], G['seg']
    t0 = time.time()
    tq = T.F2q(tstart)
    x, its, err = seg.newton_t(x, tq)
    direction = 1 if tstart == 0 else -1
    try:
        recs, folds, events, status, xe, te = T.track(QM, seg, x, tq, direction, maxsteps=5000, wall=wall)
    except Exception as e:
        return dict(start=k, status='error %r' % e, seconds=round(time.time() - t0))
    end = None
    if status == 'exit' and len(recs) >= 2:
        a, b = recs[-2], recs[-1]
        tend = 1.0 if b['t'] > 1 else 0.0
        w = (tend - a['t']) / (b['t'] - a['t'])
        end = dict(tend=tend, q=a['q'] + w * (b['q'] - a['q']), r=a['r'] + w * (b['r'] - a['r']), sS=b['sS'], sD=b['sD'], sC=b['sC'])
    return dict(start=k, tstart=float(tstart), polish=(its, err), status=status, nsteps=len(recs) - 1, folds=folds, events=events, end=end,
                start_rec=recs[0], sD=sorted(set(r['sD'] for r in recs)), sC=sorted(set(r['sC'] for r in recs)), sS=sorted(set(r['sS'] for r in recs)),
                minkap=min(r['kap'] for r in recs), maxscale=max(r['lscale'] for r in recs), tmin=min(r['t'] for r in recs), tmax=max(r['t'] for r in recs),
                tlast=recs[-1]['t'], recs=recs[::max(1, len(recs) // 200)], seconds=round(time.time() - t0))


if __name__ == '__main__':
    a = sys.argv[1:]
    name = a[0]
    base = [Fraction(v) for v in a[1:4]]; dirv = [Fraction(v) for v in a[4:7]]
    spath = a[7]; tstart = Fraction(a[8])
    wall = float(a[9]) if len(a) > 9 else 300
    maxb = int(a[10]) if len(a) > 10 else 10 ** 6
    QM = T.QModel()
    pts, hgs = T.start_points(QM, spath)
    assert [Fraction(v) for v in hgs] == [b + tstart * d for b, d in zip(base, dirv)]
    order = sorted(range(len(pts)), key=lambda k: max(abs(xi) for xi in pts[k]))[:maxb]
    jobs = [(k, pts[k], tstart, wall) for k in order]
    out = os.path.join(T.RUNS, 'track_%s' % name)
    t0 = time.time()
    print('%s: %d branches from t = %s, segment %s + t %s, wall %ss per branch' % (name, len(jobs), tstart, [str(v) for v in base], [str(v) for v in dirv], wall), flush=True)
    with Pool(4, initializer=init, initargs=(base, dirv)) as pool:
        for res in pool.imap_unordered(work, jobs):
            res['seg'] = name; res['base'] = [str(v) for v in base]; res['dir'] = [str(v) for v in dirv]
            with open(out + '.jsonl', 'a') as fh:
                fh.write(json.dumps(res) + '\n')
            line = ('branch %d: %s, %s steps, t in [%.3f, %.3f] last %.4f, folds %s, signs D %s dCI %s detS %s, events %s, min kappa %.2e, '
                    'max scale 1e%.0f, end %s (%ss)' % (res['start'], res['status'], res.get('nsteps'), res.get('tmin', -1), res.get('tmax', -1), res.get('tlast', -1),
                    ['%.4f' % f for f in res.get('folds', [])], res.get('sD'), res.get('sC'), res.get('sS'),
                    [(e['t0'], e['sD'], e['sC']) for e in res.get('events', [])], res.get('minkap', -1), res.get('maxscale', -1), res.get('end'), res.get('seconds')))
            print(line, flush=True)
            with open(out + '.txt', 'a') as fh:
                fh.write(line + '\n')
    print('done (%.0fs)' % (time.time() - t0), flush=True)
