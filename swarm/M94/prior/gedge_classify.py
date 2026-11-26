"""M94 prior-art check, first test (d): classify every E_T(R) half-arc of M81/ARCS that reaches g = 0 with a bounded
kernel-form point (gedge_mine's 'bounded' stretches) by (1) the escape exponent of the full stage-9 jet,
a = -d log|y| / d log|g| over the last decades of g (re-tracked and lifted as in gedge_jet.py), and (2) the slopes
d log|rho_i| / d log|g| of the five rows over the same stretch (from the cluster file, rows above 1e-15.5).
Numerical (float64). usage: gedge_classify.py ARCS.jsonl > out.txt
"""
import os, sys, json, time, math
os.environ['M81_STOPDELL'] = '0'
os.environ['M81_ROWEVERY'] = '1000000'
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M81'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M79', 'review'))
from gedge_mine import pts_of, stretches, describe
import arcs
from ref_et56 import Model56

TMP = os.path.join(ROOT, 'swarm', 'M79', 'scratch', 'tmp')
FLOOR = -15.5


def lsq(x, y):
    if len(x) < 2 or np.ptp(x) < 0.7:
        return None
    A = np.vstack([x, np.ones(len(x))]).T
    c, *_ = np.linalg.lstsq(A, np.asarray(y), rcond=None)
    return float(c[0])


def main():
    fn = sys.argv[1]
    cands = []
    for line in open(fn):
        r = json.loads(line)
        for dn in ('plus', 'minus'):
            a = r.get(dn)
            if not a or 'keep' not in a:
                continue
            P = pts_of(a)
            for seg in stretches(P, 'g', ('s', 'h')):
                d = describe(seg, 'g')
                if d['end_X'] < 1e3 and d.get('sl_X') and d['sl_X'][0] > -0.5:
                    # row slopes over the part of the stretch with |g| < 0.03
                    sub = [p for p in seg if abs(p['g']) < 0.03 and p.get('rho')]
                    sl = []
                    for i in range(5):
                        xs = [math.log10(abs(p['g'])) for p in sub if p['rho'][i] and math.log10(abs(p['rho'][i])) > FLOOR]
                        ys = [math.log10(abs(p['rho'][i])) for p in sub if p['rho'][i] and math.log10(abs(p['rho'][i])) > FLOOR]
                        sl.append(lsq(xs, ys))
                    last = sub[-1] if sub else None
                    cands.append(dict(index=r['index'], dn=dn, step=d['step_end'], g_end=d['g_end'], h=d['h_end'],
                                      s=d['s_end'], v=d['end_v'], X=d['end_X'], rowsl=sl,
                                      rows_last=[math.log10(abs(x)) if x else None for x in last['rho']] if last else None,
                                      g_last=last['g'] if last else None))
    seen = set()
    cands = [c for c in cands if not ((c['index'], c['dn']) in seen or seen.add((c['index'], c['dn'])))]
    print('# %d half-arcs with a bounded g -> 0 stretch' % len(cands), flush=True)
    arcs.init(os.path.join(ROOT, 'swarm', 'M81', 'starts.json'))
    M = Model56(evencore=os.path.join(TMP, 'evencore_q.pkl'))
    st_all = {r['index']: r for r in json.load(open(os.path.join(ROOT, 'swarm', 'M81', 'starts.json')))}
    print('# arc  dir  step  (h, s) at end  |v|  |X|  | escape exponent a of |y| (points)  |y| at smallest |g| | '
          'row slopes core[8] [5] [9] [6] [17] | log10 rows at the last resolved point (|g|)')
    for c in cands:
        st = st_all[c['index']]
        t0 = time.time()
        try:
            X0 = np.array([float(v) for v in st['X']])
            Y0, res, nd = arcs.TR.polish(np.concatenate([X0, [1.0]]).astype(complex), arcs.plane(11, 1.0))
            col = []
            arcs.track(Y0.real, 1 if c['dn'] == 'plus' else -1, c['step'] + 50, [float(v) for v in st['x25']],
                       collect=col)
        except Exception as ex:
            print('%6d %-5s re-track failed: %s' % (c['index'], c['dn'], ex)); continue
        gs = np.array([abs(Y[9]) for _, Y in col]) if col else np.array([])
        pts = []
        for e in np.arange(-2.0, -6.01, -0.5):
            if not len(gs):
                break
            k = int(np.argmin(np.abs(np.log10(gs + 1e-300) - e)))
            if abs(math.log10(gs[k] + 1e-300) - e) > 0.25:
                continue
            _, Y = col[k]
            h = float(Y[11]); X = Y[:11].astype(complex); g, s = X[9], X[10]
            if max(abs(s), abs(h)) < 0.04:
                continue
            try:
                y = M.lift(X, h)
                I, d25, d26 = M.choose_I(y, h, g, s)
                w = M.init_w(y, h, g, s, I)
                z = np.concatenate([y, w, [g, s]])
                z, res, last, cond = M.newton64(z, h, I, its=10)
                if res < 1e-9:
                    pts.append((math.log10(abs(z[54])), math.log10(np.max(np.abs(z[:28])))))
            except Exception:
                pass
        a = lsq([p[0] for p in pts], [p[1] for p in pts]) if pts else None
        f = lambda x: '%5.2f' % x if x is not None else '  -  '
        print('%6d %-5s %4d  (%.3f, %+.3f)  %.1e  %.1e | a %s (%d)  |y| %.1e | %s | %s (|g| %.1e)' % (
            c['index'], c['dn'], c['step'], c['h'], c['s'], c['v'], c['X'], f(-a if a is not None else None), len(pts),
            10 ** pts[-1][1] if pts else float('nan'), ' '.join(f(x) for x in c['rowsl']),
            ' '.join(f(x) for x in (c['rows_last'] or [None] * 5)), abs(c['g_last'] or 0)), flush=True)


if __name__ == '__main__':
    main()
