"""M81 item 3: certify stage 10 at a point of a real arc of E_T(R) (an arc minimum of N or a row's sign change).
The arc is re-tracked from its certified start (arcs.track, deterministic) to step K; h* = the arc point's h rounded to
a dyadic (2^-40); the kernel-form point is polished at h = h*; then points.py's chain at h*: the referee's E_T
certificate steps with h = h* (M65's 56 x 56 system 'ET' over C at fixed h; exact since h* is dyadic), q/2 = -e3_3 -
2 h s, -r/2 = -e3_1, the CORE10 point by elimination, Newton, parametric Krawczyk with P = the E_T (g, s) balls, and
the five rows' signs on X x P.
usage: refine.py STARTS.json INDEX DIRECTION(plus|minus) STEP H G S [PREC RHO]   (appends to scratch/refine.jsonl)
(the arc is re-tracked to STEP + 300 steps and the point closest to (H, G, S) is taken: the step count of a re-run can
differ slightly from the recorded one).  env M81_H1=1: h* = 1 exactly (a crossing of h = 1: the point over h = 1 is
certified); M81_REFINE_OUT: output file.)"""
import sys, os, json, time, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M79', 'review'))
import arcs


def et_box_h(M, A, X, h, prec, rho):
    out = {}
    y = M.lift(X, h)
    g, s = X[9], X[10]
    with np.errstate(over='raise', invalid='raise'):
        I, r25, r26 = M.choose_I(y, h, g, s)
        w = M.init_w(y, h, g, s, I)
        z = np.concatenate([y, w, [g, s]])
        z, res, last, cond = M.newton64(z, h, I, its=6)
    z = list(z)
    zz, st1 = A.newton(z, h, I, prec=256, its=12, tol_bits=200)
    zz, st2 = A.newton(zz, h, I, prec=prec, its=5, tol_bits=prec - 40)
    ok, marg, Xb, MX = A.krawczyk(zz, h, I, rho_bits=rho, prec=prec)
    out.update(et_krawczyk=bool(ok), et_margin=marg, et_steplast=st2, mid_real=bool(all(x.imag == 0 for x in zz)))
    return out, Xb


def main():
    sp, idx, dn, K = sys.argv[1], int(sys.argv[2]), sys.argv[3], int(sys.argv[4])
    tgt = np.array([float(v) for v in sys.argv[5:8]])
    prec = int(sys.argv[8]) if len(sys.argv) > 8 else 400
    rho = int(sys.argv[9]) if len(sys.argv) > 9 else 120
    import warnings
    warnings.simplefilter('ignore')
    t0 = time.time()
    arcs.init(sp)
    st = {r['index']: r for r in json.load(open(sp))}[idx]
    X0 = np.array([float(v) for v in st['X']])
    Y0, res, nd = arcs.TR.polish(np.concatenate([X0, [1.0]]).astype(complex), arcs.plane(11, 1.0))
    col = []
    arcs.track(Y0.real, 1 if dn == 'plus' else -1, K + 300, [float(v) for v in st['x25']], collect=col)
    dist = [np.max(np.abs(Yk[[11, 9, 10]] - tgt) / np.maximum(np.abs(tgt), 1.0)) for _, Yk in col]
    kbest = int(np.argmin(dist))
    Y = col[kbest][1]
    r = dict(rec=dict(h=float(Y[11]), g=float(Y[9]), s=float(Y[10]), step=col[kbest][0], dist=float(dist[kbest])))
    hstar = round(Y[11] * 2 ** 40) / 2 ** 40
    if os.environ.get('M81_H1', '0') == '1':      # a crossing of h = 1: certify the point over h = 1 itself
        assert abs(Y[11] - 1.0) < 0.05
        hstar = 1.0
    Yp, res, nd = arcs.TR.polish(Y.astype(complex), arcs.plane(11, hstar))
    Yp = Yp.real
    o = dict(index=idx, direction=dn, step=K, h=hstar, g=float(Yp[9]), s=float(Yp[10]), kernel_res=res,
             arc_rec=r['rec'])
    from ref_et56 import Model56, Acb56
    import c10, flint
    from flint import arb
    M = Model56(evencore=os.path.join(ROOT, 'swarm', 'M79', 'scratch', 'tmp', 'evencore_q.pkl'))
    A = Acb56(M)
    C = c10.Core()
    e, Xb = et_box_h(M, A, Yp[:11].astype(complex), hstar, prec, rho)
    o.update(e)
    flint.ctx.prec = prec
    gb, sb = Xb[54].real, Xb[55].real
    pe31 = M.U.index(M.names.index('e3_1')); pe33 = M.U.index(M.names.index('e3_3'))
    nr2b = -Xb[pe33].real - 2 * arb(hstar) * sb
    ni2b = -Xb[pe31].real
    o['g_excl0'] = bool(not gb.contains(0)); o['s_excl0'] = bool(not sb.contains(0))
    dv = gb * (gb - 4 * arb(hstar) + 4 * sb)
    o['dell'] = '+' if dv > 0 else ('-' if dv < 0 else '?')
    o['et_pass'] = bool(o['et_krawczyk'] and o['mid_real'] and o['g_excl0'] and o['s_excl0'])
    cands = C.start(hstar, float(gb.mid()), float(sb.mid()), float(nr2b.mid()), float(ni2b.mid()))
    x = None
    for kc, (rc, xc) in enumerate(cands[:8]):
        if rc > 1e-9:
            break
        xn, last, its = C.newton(xc, hstar, gb.mid(), sb.mid(), prec, its=12)
        flint.ctx.prec = prec
        d2 = abs(xn[2].mid() - nr2b.mid()) / abs(nr2b.mid()); d4 = abs(xn[4].mid() - ni2b.mid()) / abs(ni2b.mid())
        if float(d2.mid()) < 2.0 ** (-prec // 3) and float(d4.mid()) < 2.0 ** (-prec // 3):
            x = xn; o['c10_cand_used'] = kc
            o['match_nr2'] = float(d2.mid()); o['match_ni2'] = float(d4.mid())
            break
    if x is None:
        o['c10_error'] = 'no candidate keeps (nr2, ni2)'
    else:
        for rx in [r_ for r_ in (rho - 10, rho - 25, rho - 40, rho - 55, rho - 70, rho - 85) if r_ > 20]:
            ok, marg, XX = C.krawczyk_param(x, gb, sb, rx, prec, h=hstar)
            if ok:
                break
        o['c10_krawczyk'] = bool(ok); o['c10_rhoX'] = rx
        o['match_overlap'] = bool(XX[2].overlaps(nr2b) and XX[4].overlaps(ni2b))
        rows = C.rows_on_box(XX, gb, sb, prec, h=hstar)
        o['rows'] = rows
        o['signs'] = ''.join(rw['sign'][0] if rw['sign'] != '0?' else '0' for rw in rows)
        o['certified_rows'] = sum(1 for rw in rows if rw['sign'] != '0?')
        o['excluded'] = bool(o['et_pass'] and o['c10_krawczyk'] and o['match_overlap'] and o['certified_rows'] >= 1)
    o['time'] = time.time() - t0
    with open(os.environ.get('M81_REFINE_OUT', os.path.join(HERE, 'scratch', 'refine.jsonl')), 'a') as f:
        f.write(json.dumps(o) + '\n')
    print(json.dumps({k: v for k, v in o.items() if k != 'rows'}))
    if 'rows' in o:
        print('rows: ' + '; '.join('core[%d] %s %.2f' % (rw['row'], rw['sign'], rw['log10rel']) for rw in o['rows']))


if __name__ == '__main__':
    main()
