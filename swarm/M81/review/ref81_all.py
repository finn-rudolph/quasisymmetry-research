"""Referee of M81: item 1 at ALL certified real points over h = 1, in my code (ref81_check.et_cert: the M79 referee's
engine for E_T; ref81_core.Ball: M65's FastPoly evaluation and my parametric Krawczyk), from M81's x25 as the start.

Per point of swarm/M81/scratch/points.jsonl (+ points_hp.jsonl) with et_pass: the E_T certificate (h = 1, PREC bits,
box 2^-RHO), q/2 and -r/2 from the Q-model on the box, Newton at PREC bits from M81's CORE10 point (x25, 25 digits),
my parametric Krawczyk with P = the E_T box's (g, s) balls, overlap of the (nr2, ni2) balls with (q/2, -r/2), the five
rows' signs on X x P; compared with M81's signs.  (The identification of the CORE10 point -- unique real fibre point
with these (nr2, ni2) -- is checked on the sample by ref81_check.py / ref81_fibre.py, not here.)
usage: ref81_all.py OUT.jsonl WORKERS PREC RHO [INDEX,INDEX,...]"""
import sys, os, json, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, HERE)
U = None


def init():
    global U
    import ref81_check as RCK
    RCK.init(os.environ.get('REF81_WORK', '/tmp'))
    U = np.load(os.path.join(ROOT, 'swarm', 'M79', 'scratch', 'union_final.npy'), mmap_mode='r')


def work(args):
    rec, prec, rho = args
    import ref81_check as RCK
    import flint
    from flint import arb
    t0 = time.time()
    o = dict(index=rec['index'], prec='%d/2^-%d' % (prec, rho))
    try:
        X = np.array(U[rec['index']]).real.astype(complex)
        e, b = RCK.et_cert(X, 1.0, prec=prec, rho=rho)
        o.update({k: e[k] for k in ('et_pass', 'dell', 'detCJI_excl0')})
        if not e['et_pass']:
            return o
        flint.ctx.prec = prec
        B = RCK.G['B']
        P = [arb(1), b['g'], b['s']]
        xn, last = B.newton([arb(v) for v in rec['x25']], [arb(1), arb(b['g'].mid()), arb(b['s'].mid())], prec)
        for r_ in (rho - 10, rho - 20, rho - 30, rho - 40, rho - 50, rho - 60, rho - 70):
            ok, worst, XX = B.krawczyk(xn, P, r_, prec)
            if ok:
                break
        o['c10_krawczyk'] = bool(ok); o['c10_rho'] = r_
        o['overlap'] = bool(XX[2].overlaps(b['q2']) and XX[4].overlaps(b['mr2']))
        o['match'] = [float((abs(xn[2] - b['q2'].mid()) / abs(b['q2'].mid())).mid()),
                      float((abs(xn[4] - b['mr2'].mid()) / abs(b['mr2'].mid())).mid())]
        rows = B.rows(XX, P, prec)
        o['signs'] = ''.join(r[1] for r in rows)
        o['log10rel'] = [r[2] for r in rows]
        o['ncert'] = sum(1 for r in rows if r[1] != '0')
        o['signs_m81'] = rec['signs']
        o['agree'] = bool(o['signs'] == rec['signs'])
        o['excluded'] = bool(o['c10_krawczyk'] and o['overlap'] and o['ncert'] >= 1)
    except Exception as ex:
        import traceback
        o['error'] = repr(ex) + traceback.format_exc()[-400:]
    o['time'] = time.time() - t0
    return o


def main():
    outp, workers, prec, rho = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    only = {int(v) for v in sys.argv[5].split(',')} if len(sys.argv) > 5 else None
    R = {}
    for f in ('points.jsonl', 'points_hp.jsonl'):
        for l in open(os.path.join(ROOT, 'swarm', 'M81', 'scratch', f)):
            r = json.loads(l)
            R[r['index']] = r
    recs = [r for i, r in sorted(R.items()) if r.get('et_pass') and r.get('x25') and (only is None or i in only)]
    done = {json.loads(l)['index'] for l in open(outp)} if os.path.exists(outp) else set()
    todo = [(r, prec, rho) for r in recs if r['index'] not in done]
    print('# ref81_all: %d points, %d to do; %d workers, PREC %d, RHO %d; %s' % (len(recs), len(todo), workers, prec, rho,
          time.strftime('%Y-%m-%d %H:%M')), flush=True)
    from concurrent.futures import ProcessPoolExecutor
    t0 = time.time(); k = 0
    with open(outp, 'a') as fo, ProcessPoolExecutor(max_workers=workers, initializer=init) as ex:
        for o in ex.map(work, todo, chunksize=4):
            fo.write(json.dumps(o) + '\n'); fo.flush()
            k += 1
            if k % 100 == 0 or o.get('error') or not o.get('agree', True) or not o.get('excluded', True):
                print('  %d done (%.0f s); %s' % (k, time.time() - t0, {kk: o.get(kk) for kk in ('index', 'et_pass', 'excluded', 'signs', 'agree', 'error')}), flush=True)
    print('# finished %d in %.0f s' % (k, time.time() - t0), flush=True)


if __name__ == '__main__':
    main()
