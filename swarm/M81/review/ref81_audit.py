"""Referee of M81: audit of the elimination start (can it pick a wrong root?).  Per point: M81's c10.Core.start lists
the candidates (all solutions of core[0], core[2], core[3] with (nr2, ni2) fixed to the E_T values, completed); every
candidate with residual < 1e-6 is continued by Newton on the full stage-9 core (all five unknowns free) at the target
parameters in arb at 256 bits (from a float64 Newton limit where the direct arb Newton does not converge; 'nball' counts
those); the distinct limits that keep (nr2, ni2) to 1e-12 are counted (one = no ambiguity among the candidates), and
the one M81 used (x25) must be it (to 1e-12).
Parameters and (q/2, -r/2): M81's float64 values in points.jsonl (the audit tests the candidates, not the E_T point).
usage: ref81_audit.py OUT.jsonl WORKERS (all | N SEED | INDEX,INDEX,...)"""
import sys, os, json, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M81'))
G = {}


def init():
    import ref81_core as RC
    import c10
    raw = RC.RF.load_core()
    G['f'] = RC.F64(raw, range(5)); G['B'] = RC.Ball(raw); G['C'] = c10.Core()


def work(rec):
    import ref81_core as RC
    from flint import arb
    import flint
    t0 = time.time()
    o = dict(index=rec['index'])
    try:
        g, s, q2, mr2 = rec['g'], rec['s'], rec['nr2'], rec['ni2']
        cands = G['C'].start(1.0, g, s, q2, mr2)
        f = G['f'].at(1.0, g, s)
        lims, keep, nball, nsmall = [], [], 0, 0
        for rc, xc in cands:
            if rc > 1e-6:
                continue
            nsmall += 1
            # Newton in arb at 256 bits from the candidate (float64 stalls at 1e-8..1e-7 on ill-conditioned points);
            # if it does not converge, float64 Newton first and the arb polish after
            xb, last = G['B'].newton([arb(v) for v in xc], [arb(1), arb(g), arb(s)], 256, its=30)
            if not (last < 2.0 ** -150):
                x1, ok, r1 = RC.newton64(f, xc, its=30, tol=1e-13)
                if not ok:
                    continue
                xb, last = G['B'].newton([arb(v) for v in x1], [arb(1), arb(g), arb(s)], 256, its=30)
                if not (last < 2.0 ** -150):
                    continue
                nball += 1
            x1 = np.array([float(v.mid()) for v in xb])
            if any(np.max(np.abs(x1 - y) / np.maximum(np.abs(y), 1.0)) < 1e-10 for y in lims):
                continue
            lims.append(x1)
            if max(abs(x1[2] - q2) / max(abs(q2), 1), abs(x1[4] - mr2) / max(abs(mr2), 1)) < 1e-12:
                keep.append(x1)
        xa = np.array([float(v) for v in rec['x25']])
        o.update(ncand=len(cands), nsmall=nsmall, nlims=len(lims), nkeep=len(keep), nball=nball,
                 m81_is_keeper=bool(any(np.max(np.abs(k - xa) / np.maximum(np.abs(xa), 1.0)) < 1e-12 for k in keep)))
    except Exception as ex:
        import traceback
        o['error'] = repr(ex) + traceback.format_exc()[-300:]
    o['time'] = time.time() - t0
    return o


def main():
    outp, workers = sys.argv[1], int(sys.argv[2])
    R = {}
    for fn in ('points.jsonl', 'points_hp.jsonl'):
        for l in open(os.path.join(ROOT, 'swarm', 'M81', 'scratch', fn)):
            r = json.loads(l)
            R[r['index']] = r
    ok = sorted(i for i, r in R.items() if r.get('et_pass') and r.get('x25'))
    a = sys.argv[3]
    if a == 'all':
        pick = ok
    elif ',' in a:
        pick = [int(v) for v in a.split(',')]
    else:
        pick = sorted(np.random.default_rng(int(sys.argv[4])).choice(ok, int(a), replace=False).tolist())
    done = {json.loads(l)['index'] for l in open(outp)} if os.path.exists(outp) else set()
    todo = [R[i] for i in pick if i not in done]
    print('# ref81_audit: %d points, %d to do; %s' % (len(pick), len(todo), time.strftime('%Y-%m-%d %H:%M')), flush=True)
    from concurrent.futures import ProcessPoolExecutor
    with open(outp, 'a') as fo, ProcessPoolExecutor(max_workers=workers, initializer=init) as ex:
        for o in ex.map(work, todo, chunksize=2):
            fo.write(json.dumps(o) + '\n'); fo.flush()
            if o.get('error') or o.get('nkeep') != 1 or not o.get('m81_is_keeper'):
                print('  %s' % o, flush=True)
    print('# finished', flush=True)


if __name__ == '__main__':
    main()
