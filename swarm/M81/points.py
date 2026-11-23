"""M81 item 1: stage 10 at the certified real points of E_T over h = 1 (fact b86eef18), M65's test (fact 13aaadad).

Per real point of M79's union (|Im| / max(|X|, 1) < 1e-8, the referee's selection in swarm/M79/review/ref_cert_many.py):
1. E_T: the referee's certificate rerun (swarm/M79/review/ref_et56.py, ref_sample.check_point's steps: lift, float64
   Newton, acb Newton at 256 and PREC bits, complex Krawczyk on a box of relative radius 2^-RHO): one zero of M65's
   56 x 56 system 'ET' (h = 1) in the box, real (real midpoint, conjugation-symmetric box), g s != 0 on the box,
   within 1e-6 (scaled) of M79's point.  From the box: g, s and q/2 = -e3_3 - 2hs, -r/2 = -e3_1 (M56's Q-model:
   u2_200 = -e3_3 - 2 h s, u1_200 = e3_1, q = 2 u2_200, r = 2 u1_200) as real balls; D_ell sign g (g - 4h + 4s).
2. CORE10 (c10.py): the stage-9 point with nr2 = q/2, ni2 = -r/2 at (1, g, s) by elimination (all solutions of three
   core rows with nr2, ni2 fixed; the one satisfying all five), Newton at PREC bits, parametric Krawczyk (arb) with the
   parameter box P = the E_T box's (g, s) (it contains the true E_T parameters): for every p in P exactly one zero of
   core[0..4] in X.  The match: nr2 - q/2 and ni2 + r/2 at the midpoints (relative), and the balls overlap.
3. The five informative stage-10 rows core[8], core[5], core[9], core[6], core[17] on X x P: certified signs ('0?' if
   the enclosure contains 0) and log10 |f| / f_abs at the midpoint (f_abs = sum of |terms|, M65's scale).
usage: points.py UNION.npy OUT.jsonl WORKERS PREC RHO [LIMIT|-] [INDEX,INDEX,...]
"""
import sys, os, json, time, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M79', 'review'))

M = A = C = U = None


def init(upath):
    global M, A, C, U
    import warnings
    warnings.simplefilter('ignore')
    from ref_et56 import Model56, Acb56
    import c10
    M = Model56(evencore=os.path.join(ROOT, 'swarm', 'M79', 'scratch', 'tmp', 'evencore_q.pkl'))
    A = Acb56(M)
    C = c10.Core()
    U = np.load(upath, mmap_mode='r')


def et_box(X, prec, rho):
    """the referee's steps (ref_sample.check_point) up to the Krawczyk box"""
    out = {}
    y = M.lift(X, 1.0)
    g, s = X[9], X[10]
    try:
        with np.errstate(over='raise', invalid='raise'):
            I, r25, r26 = M.choose_I(y, 1.0, g, s)
            w = M.init_w(y, 1.0, g, s, I)
            z = np.concatenate([y, w, [g, s]])
            z, res, last, cond = M.newton64(z, 1.0, I, its=6)
        if not (np.all(np.isfinite(z)) and res < 1e-6):
            raise ValueError('float64 Newton did not converge')
        z = list(z)
    except (FloatingPointError, ValueError, np.linalg.LinAlgError):
        I, w = A.init_w_acb(y, 1.0, g, s)
        z = [complex(v) for v in y] + w + [complex(g), complex(s)]
        out['float64_overflow'] = True
    zz, st1 = A.newton(z, 1, I, prec=256, its=12, tol_bits=200)
    zz, st2 = A.newton(zz, 1, I, prec=prec, its=4, tol_bits=prec - 40)
    ok, marg, Xb, MX = A.krawczyk(zz, 1, I, rho_bits=rho, prec=prec)
    out.update(et_krawczyk=bool(ok), et_margin=marg, et_steplast=st2)
    out['mid_real'] = bool(all(x.imag == 0 for x in zz))
    zm = np.array([complex(x.mid()) for x in zz])
    ycore = [M.U.index(i) for i in M.core]
    mine = np.array([zm[k] for k in ycore] + [zm[54], zm[55]])
    theirs = X[[0, 1, 2, 3, 4, 9, 10]]
    out['dist_to_M79'] = float(np.max(np.abs(mine - theirs) / np.maximum(np.abs(theirs), 1.0)))
    return out, Xb, zz


def work(args):
    i, prec, rho = args
    import flint
    from flint import arb
    t0 = time.time()
    X = np.array(U[i]).real.astype(complex)
    o = {'index': int(i)}
    try:
        e, Xb, zz = et_box(X, prec, rho)
        o.update(e)
        flint.ctx.prec = prec
        gb, sb = Xb[54].real, Xb[55].real
        pe31 = M.U.index(M.names.index('e3_1')); pe33 = M.U.index(M.names.index('e3_3'))
        e31, e33 = Xb[pe31].real, Xb[pe33].real
        nr2b = -e33 - 2 * sb          # q/2 at h = 1
        ni2b = -e31                   # -r/2
        o['g_excl0'] = bool(not gb.contains(0)); o['s_excl0'] = bool(not sb.contains(0))
        dv = gb * (gb - 4 + 4 * sb)
        o['dell'] = '+' if dv > 0 else ('-' if dv < 0 else '?')
        o['et_pass'] = bool(o['et_krawczyk'] and o['mid_real'] and o['g_excl0'] and o['s_excl0'] and o['dist_to_M79'] < 1e-6)
        o['g40'] = gb.mid().str(40, radius=False); o['s40'] = sb.mid().str(40, radius=False)
        o['g'] = float(gb.mid()); o['s'] = float(sb.mid())
        o['nr2'] = float(nr2b.mid()); o['ni2'] = float(ni2b.mid())
        o['t_et'] = time.time() - t0
        if not o['et_pass']:
            return o
        # CORE10 start
        t1 = time.time()
        cands = C.start(1, o['g'], o['s'], o['nr2'], o['ni2'])
        o['c10_ncand'] = len(cands)
        o['c10_res1'] = cands[0][0] if cands else None
        o['c10_res2'] = cands[1][0] if len(cands) > 1 else None
        if not cands or cands[0][0] > 1e-9:
            o['c10_error'] = 'no start'
            return o
        # candidates in order of residual: the first whose Newton limit keeps nr2 = q/2, ni2 = -r/2 (at PREC bits)
        flint.ctx.prec = prec
        x = None
        for kc, (rc, xc) in enumerate(cands[:8]):
            if rc > 1e-9:
                break
            xn, last, its = C.newton(xc, 1, gb.mid(), sb.mid(), prec, its=12)
            flint.ctx.prec = prec
            d2 = abs(xn[2].mid() - nr2b.mid()) / abs(nr2b.mid()); d4 = abs(xn[4].mid() - ni2b.mid()) / abs(ni2b.mid())
            if float(d2.mid()) < 2.0 ** (-prec // 3) and float(d4.mid()) < 2.0 ** (-prec // 3):
                x = xn
                o['c10_cand_used'] = kc
                break
        if x is None:
            o['c10_error'] = 'no candidate keeps (nr2, ni2)'
            return o
        o['c10_newton_last'] = last
        for rx in [r_ for r_ in (rho - 10, rho - 25, rho - 40, rho - 55, rho - 70, rho - 85) if r_ > 20]:
            ok, marg, XX = C.krawczyk_param(x, gb, sb, rx, prec)
            if ok:
                break
        o['c10_krawczyk'] = bool(ok); o['c10_rhoX'] = rx; o['c10_margin'] = marg
        flint.ctx.prec = prec
        d2 = abs(x[2].mid() - nr2b.mid()) / abs(nr2b.mid()); d4 = abs(x[4].mid() - ni2b.mid()) / abs(ni2b.mid())
        o['match_nr2'] = float(d2.mid()); o['match_ni2'] = float(d4.mid())
        o['match_overlap'] = bool(XX[2].overlaps(nr2b) and XX[4].overlaps(ni2b))
        o['x25'] = [t.mid().str(25, radius=False) for t in x]
        rows = C.rows_on_box(XX, gb, sb, prec)
        o['rows'] = rows
        o['signs'] = ''.join(r['sign'][0] if r['sign'] != '0?' else '0' for r in rows)
        o['certified_rows'] = sum(1 for r in rows if r['sign'] != '0?')
        o['excluded'] = bool(o['c10_krawczyk'] and o['match_overlap'] and o['certified_rows'] >= 1)
        o['t_c10'] = time.time() - t1
    except Exception as ex:
        import traceback
        o['error'] = repr(ex) + traceback.format_exc()[-400:]
    o['time'] = time.time() - t0
    return o


def main():
    upath, outp, workers, prec, rho = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    limit = int(sys.argv[6]) if len(sys.argv) > 6 and ',' not in sys.argv[6] and sys.argv[6] != '-' else None
    only = [int(v) for v in sys.argv[7].split(',')] if len(sys.argv) > 7 else None
    Ua = np.array(np.load(upath, mmap_mode='r'))
    idx = np.where(np.max(np.abs(Ua.imag) / np.maximum(np.abs(Ua), 1.0), axis=1) < 1e-8)[0]
    g, s = Ua[idx, 9].real, Ua[idx, 10].real
    dell = g * (g - 4 + 4 * s) > 0
    order = list(idx[dell]) + list(idx[~dell])          # D_ell first
    if limit:
        order = order[:limit]
    if only:
        order = [i for i in order if int(i) in set(only)]
    done = set()
    if os.path.exists(outp):
        for line in open(outp):
            done.add(json.loads(line)['index'])
    todo = [int(i) for i in order if int(i) not in done]
    print('# points.py %s: %d real points (%d in D_ell by float64), %d done, %d to do; %d workers, PREC %d, RHO %d; %s'
          % (upath, len(idx), int(dell.sum()), len(done), len(todo), workers, prec, rho, time.strftime('%Y-%m-%d %H:%M')), flush=True)
    from concurrent.futures import ProcessPoolExecutor
    t0 = time.time()
    k = 0
    with open(outp, 'a') as fo, ProcessPoolExecutor(max_workers=workers, initializer=init, initargs=(upath,)) as ex:
        for o in ex.map(work, [(i, prec, rho) for i in todo], chunksize=2):
            fo.write(json.dumps(o) + '\n'); fo.flush()
            k += 1
            if k % 50 == 0:
                print('  %d done (%.0f s)' % (k, time.time() - t0), flush=True)
    print('# finished %d in %.0f s' % (k, time.time() - t0), flush=True)


if __name__ == '__main__':
    main()
