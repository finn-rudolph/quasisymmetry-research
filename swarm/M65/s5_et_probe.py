"""M65 s5: bounded probe of E_T(R) (brief item 3; M56 REVIEW "Open ends").

From a certified real zero of det S (M56: runs/cert_1_6_1_m2o5_k22.json or ..._k34.json; (h, g) = (1, 6), s = s*)
follow the real curve (H_R intersected with h = 1) in g: system 'H' of m65_et.py (unknowns y, null vector n, s; g the parameter),
natural-parameter continuation with a secant predictor.  Along it

    sigma = det[v, k] / (|v| |k|),   k = (n_P, n_u11) (the direction of Pi(y)),   v = (q + 4hs, -q + (g - 4h)s);

n is continuous along the path (normalised against the previous n), so the sign of sigma is well defined.  A sign
change of sigma is refined by Newton on the system 'ET' (v in Pi as equations) and certified by Krawczyk.
usage: s5_et_probe.py CERT_JSON DG NSTEPS [--tag TAG] [--tmax SECONDS] [--gmin a] [--gmax b]
   DG: first step in g (signed).  Output: runs/et_<TAG>.txt, runs/et_<TAG>.json
"""
import sys, os, json, time, math
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import flint
from flint import fmpq, arb
import m65_et as E

HERE = os.path.dirname(os.path.abspath(__file__))
PREC = 500


def main():
    a = sys.argv[1:]
    opt = {}
    for key in ('--tag', '--tmax', '--gmin', '--gmax', '--dgmax'):
        if key in a:
            k = a.index(key)
            opt[key] = a[k + 1]
            a = a[:k] + a[k + 2:]
    d = json.load(open(a[0]))
    d2 = json.load(open(a[0].replace('.json', '_cert2.json')))
    dg0 = Fraction(a[1]); nsteps = int(a[2])
    tag = opt.get('--tag', os.path.basename(a[0])[5:-5] + ('_up' if dg0 > 0 else '_dn'))
    dgmax = float(opt.get('--dgmax', 0.5))
    tmax = float(opt.get('--tmax', 3000)); gmin = float(opt.get('--gmin', 0.3)); gmax = float(opt.get('--gmax', 40))
    log = open(os.path.join(HERE, 'runs', 'et_%s.txt' % tag), 'a')

    def out(s):
        print(s, flush=True)
        log.write(s + '\n'); log.flush()

    t00 = time.time()
    flint.ctx.prec = PREC
    Mo = E.Model()
    base = [Fraction(v) for v in d['base']]; dirv = [Fraction(v) for v in d['dir']]
    tmid = (Fraction(d2['t1']) + Fraction(d2['t2'])) / 2
    h, g, s = [b + tmid * dd for b, dd in zip(base, dirv)]
    y = [E.F2q(Fraction(v)) for v in d['x_mid']]
    out('# s5_et_probe %s, dg %s, %d steps; start (h, g, s) = (%s, %s, %.15f); model loaded %.0fs; %s'
        % (a[0], dg0, nsteps, h, g, float(s), time.time() - t00, time.strftime('%Y-%m-%d %H:%M')))
    hq, gq, sq = E.F2q(h), E.F2q(g), E.rnd(E.F2q(s), PREC)
    harb = arb(hq)
    n0, S, e = Mo.null_vector([arb(x) for x in y], harb, arb(gq), arb(sq))
    out('start: max |F| = %.2e; S = [[%.4e, %.4e], [%.4e, %.4e]]' % (max(abs(float(f.mid())) for f in e['F']),
        float(S[0][0].mid()), float(S[0][1].mid()), float(S[1][0].mid()), float(S[1][1].mid())))
    nq = [E.a2q(x) for x in n0]
    # normalise n so that max |n_c| = 1
    mx = max(abs(x) for x in nq)
    nq = [x / mx for x in nq]

    def cvec_of(nq_):
        nn = sum((x * x for x in nq_), fmpq(0))
        return [arb(x / nn) for x in nq_]

    def sigma_of(z, gq_):
        R, J, info = Mo.sys_H([arb(x) for x in z], harb, arb(gq_), cvec)
        v = info['v']
        k = (arb(z[54]), arb(z[55]))
        det = v[0] * k[1] - v[1] * k[0]
        sg = det / ((v[0] ** 2 + v[1] ** 2).sqrt() * (k[0] ** 2 + k[1] ** 2).sqrt())
        return float(sg.mid()), (float(v[0].mid()), float(v[1].mid())), (float(k[0].mid()), float(k[1].mid())), float(info['q'].mid())

    cvec = cvec_of(nq)
    z = list(y) + nq + [sq]
    t1 = time.time()
    z, conv, its, err = E.newton(lambda zz: Mo.sys_H(zz, harb, arb(gq), cvec), z, prec=PREC, tol=1e-60, maxit=12, verbose=True)
    out('validation (system H at g = %s): converged %s in %d its (%.1e), s = %s  (M56: 0.97463796683914879341 for k22, '
        '0.81490899940751375041 for k34); %.0fs per Newton run' % (g, conv, its, err, arb(z[56]).str(25, radius=False), time.time() - t1))
    if not conv:
        return
    sg, v, k, q = sigma_of(z, gq)
    out('g = %.6f  s = %.12f  sigma = %+.6f  v = (%.5f, %.5f)  k = (%.4e, %.4e)  q = %.6f  g*v = %.4f'
        % (float(g), E.qfl(z[56]), sg, v[0], v[1], k[0], k[1], q, float(g) * (float(g) - 4 * float(h) + 4 * E.qfl(z[56]))))
    path = [(gq, z, sg)]
    dg = E.F2q(dg0)
    zprev = gprev = None
    found = None
    for step in range(nsteps):
        if time.time() - t00 > tmax:
            out('time limit reached')
            break
        gcur, zcur, sgcur = path[-1]
        gn = gcur + dg
        if not (gmin < E.qfl(gn) < gmax):
            out('g range left')
            break
        if zprev is not None:
            wgt = (gn - gcur) / (gcur - gprev)
            zp = [E.rnd(zi + wgt * (zi - zo), PREC) for zi, zo in zip(zcur, zprev)]
        else:
            zp = list(zcur)
        cvec = cvec_of(zcur[28:56])
        zn, conv, its, err = E.newton(lambda zz: Mo.sys_H(zz, harb, arb(gn), cvec), zp, prec=PREC, tol=1e-40, maxit=10)
        # reject a jump: relative change of y bounded
        jump = max(abs(E.qfl((zn[i] - zcur[i]) / max(abs(zcur[i]), fmpq(1, 10 ** 30)))) for i in range(28)) if conv else float('inf')
        if not conv or jump > 0.5:
            dg = dg / 2
            if abs(E.qfl(dg)) < 1e-7:
                out('step underflow at g = %.8f (fold of the curve in g, or a singular point); stop' % E.qfl(gcur))
                break
            continue
        sg, v, k, q = sigma_of(zn, gn)
        sval = E.qfl(zn[56])
        out('g = %.6f  s = %.12f  sigma = %+.6f  v = (%.5f, %.5f)  k = (%.4e, %.4e)  q = %.6f  g*v = %.4f  (%d its, dg %.3g, %.0fs)'
            % (E.qfl(gn), sval, sg, v[0], v[1], k[0], k[1], q, E.qfl(gn) * (E.qfl(gn) - 4 * float(h) + 4 * sval), its, E.qfl(dg), time.time() - t00))
        zprev, gprev = zcur, gcur
        path.append((gn, zn, sg))
        if sg * sgcur < 0:
            out('SIGN CHANGE of sigma between g = %.8f and g = %.8f' % (E.qfl(gcur), E.qfl(gn)))
            found = (path[-2], path[-1])
            break
        if its <= 6 and abs(E.qfl(dg)) < dgmax:
            dg = dg * fmpq(3, 2)
    res = dict(cert=a[0], path=[(E.qfl(p[0]), E.qfl(p[1][56]), p[2]) for p in path])
    if found:
        (ga, za, sa), (gb, zb, sb) = found
        # linear interpolation to sigma = 0, then Newton on 'ET'
        lam = sa / (sa - sb)
        lq = E.F2q(Fraction(lam))
        gi = ga + lq * (gb - ga)
        zi = [E.rnd(x + lq * (yb - x), PREC) for x, yb in zip(za, zb)]
        yy, nn, ss = zi[:28], zi[28:56], zi[56]
        R, J, info = Mo.sys_H([arb(x) for x in zi], harb, arb(gi), cvec)
        v = info['v']
        kk = (arb(nn[26]), arb(nn[27]))
        lam2 = (v[0] * kk[0] + v[1] * kk[1]) / (kk[0] ** 2 + kk[1] ** 2)
        w0 = [E.a2q(lam2 * arb(x)) for x in nn[:26]]
        zet = yy + w0 + [gi, ss]
        zet, conv, its, err = E.newton(lambda zz: Mo.sys_ET(zz, harb), zet, prec=PREC, tol=1e-60, maxit=30, verbose=True)
        out('Newton on ET: converged %s (%d its, %.1e); (g, s) = (%.15f, %.15f)' % (conv, its, err, E.qfl(zet[54]), E.qfl(zet[55])))
        if conv:
            zet, conv2, its2, err2 = E.newton(lambda zz: Mo.sys_ET(zz, harb), zet, prec=3600, tol=1e-700, maxit=12)
            ok, marg = E.krawczyk(lambda zz: Mo.sys_ET(zz, harb), zet, rho_bits=500, prec=3600)
            flint.ctx.prec = 3600
            R, J, info = Mo.sys_ET([arb(x) for x in zet], harb)
            gg, ss2 = E.qfl(zet[54]), E.qfl(zet[55])
            out('E_T(R) candidate: (h, g, s) = (%s, %.20f, %.20f); g*v = %.6f (%s); q = %s; v = (%s, %s); Krawczyk %s (max margin %.2e)'
                % (h, gg, ss2, gg * (gg - 4 * float(h) + 4 * ss2), 'ell' if gg * (gg - 4 * float(h) + 4 * ss2) > 0 else 'hyp',
                   info['q'].str(15, radius=False), info['v'][0].str(12, radius=False), info['v'][1].str(12, radius=False),
                   'PASS' if ok else 'FAIL', max(marg)))
            res['ET'] = dict(h=str(h), g=gg, s=ss2, krawczyk=ok, max_margin=max(marg), rho_bits=500,
                             z=[str(Fraction(int(E.rnd(x, 1200).p), int(E.rnd(x, 1200).q))) for x in zet])
    json.dump(res, open(os.path.join(HERE, 'runs', 'et_%s.json' % tag), 'w'))
    out('# done %.0fs' % (time.time() - t00))


if __name__ == '__main__':
    main()
