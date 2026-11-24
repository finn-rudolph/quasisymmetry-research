"""Referee of M81: M65's construction of the CORE10 point of a real E_T jet (fact 13aaadad), rerun at sample points,
in code independent of M81's points.py / c10.py.

Per job (a real point of E_T over h = 1, given by a kernel-form start X = (e3_1, e3_2, e3_3, e4_2, e4_4, w0..w3, g, s)):
1. E_T: the M79 referee's engine (swarm/M79/review/ref_et56.py: M65's 56 x 56 system 'ET' on M56's Q-model, complex
   Krawczyk, 400 bits, box 2^-120), driven here; real midpoint (conjugation-symmetric box), g s != 0 and the D_ell sign
   on the box, and det C_{J,I} != 0 on the box (a 26 x 26 minor; rank C = 26 with bcdabf6c).  q = 2 u2_200 evaluated
   on the box from the Q-model's polynomial (not from the formula -2 e3_3 - 4hs), r = 2 u1_200 = 2 e3_1 likewise.
2. M65's construction (s11_transport.py): msolve's real fibre of CORE10's stage-9 core at a rational point near the
   target (g, s rounded to 4 significant digits, env REF81_SIG; 3 for the jobs after the first 12; M65's
   realfib.run_point), every real fibre point continued to the
   target midpoint parameters (float64, ref81_core.track), the distinct real limits listed by their distance to
   (q/2, -r/2) in (nr2, ni2).  Expect exactly one match.
3. The matched point: Newton at 400 bits (M65's FastPoly), parametric Krawczyk with P = the E_T box's (g, s) balls
   (h exact), the five rows' signs on X x P; the balls of nr2, ni2 must overlap those of q/2, -r/2.
4. Comparison with M81 (x25, signs) and an audit of M81's elimination candidates (c10.Core.start, M81's code, used
   only to list candidates): each candidate continued by Newton (float64) at the target; how many distinct fibre
   points they reach and how many of those keep (nr2, ni2).
usage: ref81_check.py JOBS.json OUT.jsonl WORKERS THREADS   (JOBS: list of {tag, X: [11 floats], h, m81: {...}, and
optionally prec, rho: 1000, 300 for points near g = s = 0, as M81})
"""
import sys, os, json, time, math
from fractions import Fraction
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M79', 'review'))

G = {}


def init(work):
    import warnings
    warnings.simplefilter('ignore')
    os.environ['M65_WORK'] = work
    from ref_et56 import Model56, Acb56
    import ref81_core as RC
    RC.RF.WORK = work
    G['M'] = M = Model56(evencore=os.path.join(ROOT, 'swarm', 'M79', 'scratch', 'tmp', 'evencore_q.pkl'))
    G['A'] = Acb56(M)
    G['raw'] = RC.RF.load_core()
    G['f'] = RC.F64(G['raw'], range(5))
    G['B'] = RC.Ball(G['raw'])
    import pickle
    Q = pickle.load(open(os.path.join(ROOT, 'swarm', 'M56', 'runs', 'qmodel.pkl'), 'rb'))
    G['u1'] = Q['ex']['u1_200']


def et_cert(X, h, prec=400, rho=120):
    import flint
    from flint import acb, arb, acb_mat
    import scipy.linalg as sl
    M, A = G['M'], G['A']
    o = {}
    y = M.lift(X, h)
    g, s = X[9], X[10]
    try:
        with np.errstate(over='raise', invalid='raise'):
            I, _, _ = M.choose_I(y, h, g, s)
            w = M.init_w(y, h, g, s, I)
            z = np.concatenate([y, w, [g, s]])
            z, res, last, cond = M.newton64(z, h, I, its=8)
        if not (np.all(np.isfinite(z)) and res < 1e-6):
            raise ValueError('float64 Newton did not converge')
        z = list(z)
    except (FloatingPointError, ValueError, np.linalg.LinAlgError):
        I, w = A.init_w_acb(y, h, g, s)          # the jet overflows float64: start in acb (as the M79 referee)
        z = [complex(v) for v in y] + w + [complex(g), complex(s)]
        o['acb_start'] = True
    zz, _ = A.newton(list(z), h, I, prec=256, its=12, tol_bits=200)
    zz, st = A.newton(zz, h, I, prec=prec, its=5, tol_bits=prec - 40)
    ok, marg, Xb, MX = A.krawczyk(zz, h, I, rho_bits=rho, prec=prec)
    flint.ctx.prec = prec
    o['et_krawczyk'] = bool(ok); o['et_margin'] = marg
    o['mid_real'] = bool(all(x.imag == 0 for x in zz))
    gb, sb = Xb[54], Xb[55]
    o['g_excl0'] = bool(not gb.contains(0)); o['s_excl0'] = bool(not sb.contains(0))
    hb = acb(h)
    dv = gb * (gb - 4 * hb + 4 * sb)
    o['dell'] = '+' if dv.real > 0 else ('-' if dv.real < 0 else '?')
    # q = 2 u2_200 on the box from the Q-model polynomial; r/2 = u1_200 likewise
    A._prep()
    x = [acb(0)] * M.nv
    for k, i in enumerate(M.U):
        x[i] = Xb[k]
    x[M.ih] = hb; x[M.ig] = gb; x[M.is_] = sb
    q = acb(0)
    for t, c, fac in A.qt:
        p = c
        for v, e in fac:
            p = p * x[v] ** e
        q += p
    r2 = acb(0)
    for mon, c in G['u1'].items():
        p = acb(int(c))
        for v, e in enumerate(mon):
            if e:
                p = p * x[v] ** e
        r2 += p
    # rank C = 26: a 26 x 26 minor of C_I on the box (rows by pivoted QR), as the M79 referee
    def l2(v):
        a = arb(abs(v).upper())
        if a == 0:
            return -10000
        t = float((a.log() / arb(2).log()).mid())
        return math.floor(t) if t == t else -10000
    ce = [max(l2(MX[r][c]) for r in range(28)) for c in I]
    Cs = np.array([[complex((MX[r][c] * arb(2) ** (-e - 1)).mid()) for c, e in zip(I, ce)] for r in range(28)])
    _, _, piv = sl.qr(Cs.T, pivoting=True)
    Jr = sorted(piv[:26].tolist())
    D = acb_mat([[MX[r][c] for c in I] for r in Jr]).det()
    o['detCJI_excl0'] = bool(not D.contains(0))
    o['et_pass'] = bool(o['et_krawczyk'] and o['mid_real'] and o['g_excl0'] and o['s_excl0'])
    balls = dict(g=gb.real, s=sb.real, q2=(q / 2).real, mr2=(-r2).real)
    ycore = [M.U.index(i) for i in M.core]
    zm = np.array([complex(v.mid()) for v in zz])
    o['dist_to_start'] = float(np.max(np.abs(np.array([zm[k] for k in ycore] + [zm[54], zm[55]]) - X[[0, 1, 2, 3, 4, 9, 10]])
                                      / np.maximum(np.abs(X[[0, 1, 2, 3, 4, 9, 10]]), 1.0)))
    return o, balls


def work(job):
    import flint
    from flint import arb
    import ref81_core as RC
    t0 = time.time()
    o = dict(tag=job['tag'])
    try:
        h = float(job.get('h', 1.0))
        X = np.array(job['X'], dtype=float).astype(complex)
        PREC, RHO = int(job.get('prec', 400)), int(job.get('rho', 120))
        e, b = et_cert(X, h, prec=PREC, rho=RHO)
        o.update(e)
        flint.ctx.prec = PREC
        gm, sm = float(b['g'].mid()), float(b['s'].mid())
        q2, mr2 = float(b['q2'].mid()), float(b['mr2'].mid())
        o.update(g=gm, s=sm, q2=q2, mr2=mr2, g40=b['g'].mid().str(40, radius=False), s40=b['s'].mid().str(40, radius=False))
        o['t_et'] = time.time() - t0
        if not o['et_pass']:
            return o
        # --- M65's construction: msolve's real fibre at a nearby rational point, continued to the target
        sig = int(os.environ.get('REF81_SIG', '4'))      # significant digits of the rational point (msolve's cost grows
        gq, sq = Fraction('%.*g' % (sig, gm)), Fraction('%.*g' % (sig, sm))      # with their height)
        hq = Fraction(h).limit_denominator(2 ** 60)
        assert float(hq) == h
        t1 = time.time()
        name = 'm65_fib_%s_%s_%s.ms.out' % tuple(str(p).replace('/', 'o').replace('-', 'm') for p in (hq, gq, sq))
        fout = os.path.join(RC.RF.WORK, name)
        if os.path.exists(fout) and os.path.getsize(fout) > 0:      # msolve's answer from an interrupted run
            boxes = RC.RF.parse_boxes(open(fout).read())
            o['msolve'] = dict(par=[str(hq), str(gq), str(sq)], t=0.0, nreal=len(boxes), sha='cached')
        else:
            wi, boxes, dt = RC.RF.run_point(G['raw'], (hq, gq, sq), 128, threads=job.get('threads', 2), timeout=3000)
            o['msolve'] = dict(par=[str(hq), str(gq), str(sq)], t=dt, nreal=len(boxes), sha=wi.sha256[:12])
        f = G['f']
        lims = []
        nfail = 0
        for bx in boxes:
            x0 = [float((lo + hi) / 2) for lo, hi in bx]
            x1 = RC.track(f, x0, (h, float(gq), float(sq)), (h, gm, sm))
            if x1 is None:
                nfail += 1
                continue
            if any(np.max(np.abs(x1 - y) / np.maximum(np.abs(y), 1.0)) < 1e-6 for y in lims):
                o.setdefault('ncollide', 0)
                o['ncollide'] += 1
                continue
            lims.append(x1)
        o['fibre'] = dict(nfail=nfail, ndistinct=len(lims), t=time.time() - t1)
        dist = [max(abs(x[2] - q2) / max(abs(q2), 1), abs(x[4] - mr2) / max(abs(mr2), 1)) for x in lims]
        order = np.argsort(dist)
        o['match_dists'] = [float(dist[k]) for k in order[:4]]
        o['nmatch_1e-6'] = int(sum(1 for d in dist if d < 1e-6))
        if not lims or dist[order[0]] > 1e-6:
            o['error'] = 'no real fibre point matches (q/2, -r/2)'
            return o
        xm = lims[order[0]]
        # --- 400 bits, parametric Krawczyk, rows
        B = G['B']
        P = [arb(h), b['g'], b['s']]
        xn, last = B.newton([arb(v) for v in xm], [arb(h), arb(b['g'].mid()), arb(b['s'].mid())], PREC)
        o['newton_last'] = last
        for rho in [RHO - 10 * k for k in range(1, 8)]:
            ok, worst, XX = B.krawczyk(xn, P, rho, PREC)
            if ok:
                break
        o['c10_krawczyk'] = bool(ok); o['c10_rho'] = rho; o['c10_margin'] = worst
        o['overlap'] = bool(XX[2].overlaps(b['q2']) and XX[4].overlaps(b['mr2']))
        o['match_rel'] = [float((abs(xn[2] - b['q2'].mid()) / abs(b['q2'].mid())).mid()),
                          float((abs(xn[4] - b['mr2'].mid()) / abs(b['mr2'].mid())).mid())]
        rows = B.rows(XX, P, PREC)
        o['rows'] = rows
        o['signs'] = ''.join(r[1] for r in rows)
        o['ncert'] = sum(1 for r in rows if r[1] != '0')
        o['x25'] = [v.mid().str(25, radius=False) for v in xn]
        o['excluded'] = bool(o['c10_krawczyk'] and o['overlap'] and o['ncert'] >= 1)
        # --- comparison with M81
        m = job.get('m81') or {}
        if m.get('x25'):
            xa = np.array([float(v) for v in m['x25']])
            o['dist_to_m81_x'] = float(np.max(np.abs(xa - np.array([float(v.mid()) for v in xn])) / np.maximum(np.abs(xa), 1)))
        if m.get('signs'):
            o['signs_m81'] = m['signs']
            o['signs_agree'] = bool(m['signs'] == o['signs'])
        # --- audit of M81's elimination candidates (M81's c10.start lists them; continued here by my Newton)
        sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M81'))
        import c10
        if 'C10' not in G:
            G['C10'] = c10.Core()
        cands = G['C10'].start(h, gm, sm, q2, mr2)
        f.at(h, gm, sm)
        aud = []
        for rc, xc in cands:
            x1, okc, res = RC.newton64(f, xc, its=30, tol=1e-13)
            if not okc:
                aud.append(dict(res=rc, conv=False))
                continue
            dm = float(np.max(np.abs(x1 - xm) / np.maximum(np.abs(xm), 1.0)))
            dq = max(abs(x1[2] - q2) / max(abs(q2), 1), abs(x1[4] - mr2) / max(abs(mr2), 1))
            near = [float(np.max(np.abs(x1 - y) / np.maximum(np.abs(y), 1.0))) for y in lims]
            aud.append(dict(res=rc, conv=True, to_match=dm, keeps_nr2ni2=float(dq), in_real_fibre=bool(min(near) < 1e-6)))
        o['elim'] = dict(ncand=len(cands),
                         first_good=next((k for k, a in enumerate(aud) if a.get('conv') and a['keeps_nr2ni2'] < 1e-7), None),
                         n_keep=sum(1 for a in aud if a.get('conv') and a['keeps_nr2ni2'] < 1e-7),
                         n_keep_distinct=len({round(a['to_match'], 6) for a in aud if a.get('conv') and a['keeps_nr2ni2'] < 1e-7}),
                         keep_all_are_match=all(a['to_match'] < 1e-6 for a in aud if a.get('conv') and a['keeps_nr2ni2'] < 1e-7),
                         first_res=[a['res'] for a in aud[:3]],
                         n_conv=sum(1 for a in aud if a.get('conv')),
                         n_conv_in_real_fibre=sum(1 for a in aud if a.get('conv') and a['in_real_fibre']))
    except Exception as ex:
        import traceback
        o['error'] = repr(ex) + traceback.format_exc()[-600:]
    o['time'] = time.time() - t0
    return o


def main():
    jobs = json.load(open(sys.argv[1]))
    outp, workers, threads = sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    work_dir = os.environ.get('REF81_WORK', '/tmp')
    done = set()
    if os.path.exists(outp):
        done = {json.loads(l)['tag'] for l in open(outp)}
    todo = [dict(j, threads=threads) for j in jobs if j['tag'] not in done]
    print('# ref81_check %s: %d jobs, %d done, %d to do; %d workers x %d msolve threads; %s' % (
        sys.argv[1], len(jobs), len(done), len(todo), workers, threads, time.strftime('%Y-%m-%d %H:%M')), flush=True)
    from concurrent.futures import ProcessPoolExecutor
    t0 = time.time()
    with open(outp, 'a') as fo, ProcessPoolExecutor(max_workers=workers, initializer=init, initargs=(work_dir,)) as ex:
        for o in ex.map(work, todo):
            fo.write(json.dumps(o) + '\n'); fo.flush()
            print('  %s: %s %.0f s' % (o['tag'], {k: o.get(k) for k in ('et_pass', 'dell', 'nmatch_1e-6', 'signs', 'signs_agree', 'dist_to_m81_x', 'error')}, o.get('time', 0)), flush=True)
    print('# finished in %.0f s' % (time.time() - t0), flush=True)


if __name__ == '__main__':
    main()
