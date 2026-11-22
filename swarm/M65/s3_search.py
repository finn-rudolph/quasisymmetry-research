"""M65 s3: search for REAL common zeros of the stage-9 core and k informative stage-10 rows of CORE10 (k = 1, 2, 3)
by damped Newton from the real points of a known fibre, then certify each zero by Krawczyk (exact arithmetic).

usage: s3_search.py ROWS FREE FIXED BOXES START [--max N] [--prec P] [--tag TAG] [--only i,j,..]
   ROWS  e.g. 8,5,9       informative rows added to the stage-9 core
   FREE  e.g. h,g,s       parameters treated as unknowns (as many as rows)
   FIXED e.g. h=1,g=6 or '-'   the other parameters
   BOXES msolve real boxes of a fibre (prior/fib_*_msolve_real_boxes.txt or runs/fib_*.boxes.txt)
   START h,g,s of that fibre
Output: runs/search_<TAG>.txt (log) and runs/search_<TAG>.json (certified zeros, rational midpoints).
A certified zero is a real point of the stage-9 cover (a real invariant stage-9 jet, if h g s != 0) at which the
chosen rows vanish.  The log gives, for each: (h, g, s), g*v and the region, and the relative sizes of ALL five
informative rows there (|f| / f_abs(|x|); the rows not imposed must be far from 0).
"""
import sys, os, json, time
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import flint
from flint import fmpq
import m65_core as MC

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    a = sys.argv[1:]
    opt = {}
    for key in ('--max', '--prec', '--tag', '--only', '--maxit'):
        if key in a:
            k = a.index(key)
            opt[key] = a[k + 1]
            a = a[:k] + a[k + 2:]
    rows = tuple(int(x) for x in a[0].split(','))
    free = tuple(a[1].split(','))
    fixed = {} if a[2] == '-' else {kv.split('=')[0]: Fraction(kv.split('=')[1]) for kv in a[2].split(',')}
    starts = MC.load_boxes(a[3])
    P0 = dict(zip('hgs', [Fraction(x) for x in a[4].split(',')]))
    prec = int(opt.get('--prec', 400))
    tag = opt.get('--tag', 'r%s_%s' % ('-'.join(map(str, rows)), ''.join(free)))
    only = [int(x) for x in opt['--only'].split(',')] if '--only' in opt else range(len(starts))
    nmax = int(opt.get('--max', 10 ** 9))
    maxit = int(opt.get('--maxit', 80))
    core = MC.Core()
    S = MC.System(core, rows, free, fixed)
    log = open(os.path.join(HERE, 'runs', 'search_%s.txt' % tag), 'a')

    def out(s):
        print(s, flush=True)
        log.write(s + '\n'); log.flush()

    out('# s3_search rows %s free %s fixed %s start fibre %s (%d real points), prec %d; %s'
        % (rows, free, {k: str(v) for k, v in fixed.items()}, a[4], len(starts), prec, time.strftime('%Y-%m-%d %H:%M')))
    found = []
    t0 = time.time()
    assert core.selftest(), 'FastPoly selftest failed'
    for idx in only:
        if len(found) >= nmax:
            break
        x0 = starts[idx]
        w0 = [MC.F2q(v) for v in x0] + [MC.F2q(P0[c]) for c in free]
        t1 = time.time()
        w, conv, its, err = S.newton(w0, prec=prec, tol=1e-40, maxit=maxit)
        full = S.full(w)
        h, g, s = [MC.qf(full[i]) for i in (5, 6, 7)]
        if not conv:
            out('start %3d: no convergence (%d its, |dz| %.2e; at h,g,s = %.4g, %.4g, %.4g) %.0fs' % (idx, its, err, h, g, s, time.time() - t1))
            continue
        # polish at high precision and certify
        w, conv2, its2, err2 = S.newton(w, prec=4400, tol=1e-900, maxit=14)
        full = S.full(w)
        ok, info = S.krawczyk(w, rho_bits=600)
        h, g, s = [MC.q2F(full[i]) for i in (5, 6, 7)]
        gv = g * (g - 4 * h + 4 * s)
        flint.ctx.prec = 4400
        rel = {}
        for j in MC.INFO:
            val, _ = core.FP[j].eval([flint.arb(c) for c in full], deriv=False)
            sc, _ = core.FA[j].eval([flint.arb(abs(c)) for c in full], deriv=False)
            rel[j] = MC.alog10(val) - MC.alog10(sc)
        dup = any(max(abs(float(h) - f['h']), abs(float(g) - f['g']), abs(float(s) - f['s'])) < 1e-12 * (1 + abs(float(h)) + abs(float(g)) + abs(float(s)))
                  and abs(MC.qf(w[2]) - f['nr2']) < 1e-9 * (1e-300 + abs(f['nr2'])) for f in found)
        out('start %3d: zero at (h, g, s) = (%.12g, %.12g, %.12g), g*v = %.6g (%s), x = (%s); Krawczyk %s (max margin %.1e); '
            'log10 rel size of core[8,5,9,6,17] = %s%s; %d its, %.0fs'
            % (idx, float(h), float(g), float(s), float(gv), 'ell' if gv > 0 else 'hyp',
               ', '.join('%.6g' % MC.qf(x) for x in w[:5]), 'PASS' if ok else 'FAIL', max(info['margins']),
               ' '.join('%.0f' % rel[j] for j in MC.INFO), ' DUPLICATE' if dup else '', its, time.time() - t1))
        if ok and not dup:
            found.append(dict(start=idx, h=float(h), g=float(g), s=float(s), gv=float(gv), nr2=MC.qf(w[2]),
                              rows=list(rows), free=list(free), fixed={k: str(v) for k, v in fixed.items()},
                              rel={str(j): rel[j] for j in MC.INFO}, margins=info['margins'], rho_bits=600,
                              w=[str(MC.q2F(MC.rnd(x, 1300))) for x in w]))
            json.dump(found, open(os.path.join(HERE, 'runs', 'search_%s.json' % tag), 'w'))
    out('# done: %d certified distinct zeros, %d in D_ell (g s != 0, g v > 0); %.0fs'
        % (len(found), sum(1 for f in found if f['gv'] > 0 and f['g'] * f['s'] != 0), time.time() - t0))


if __name__ == '__main__':
    main()
