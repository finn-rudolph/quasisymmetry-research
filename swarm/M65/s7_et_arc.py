"""M65 s7: E_T(R) probe by PSEUDO-ARCLENGTH continuation of the real curve H_R /\\ {h = 1} (det S = 0 on the real
stage-9 cover over the plane h = 1) through M56's certified zero, in the unknowns (y, n, s, g) (m65_et.Model.sys_Hg).
Folds in g and in s are passed.  Along the curve

    sigma = det[v, k] / (|v| |k|),  k = (n_P, n_u11),  v = (q + 4hs, -q + (g - 4h)s)

with n continuous (normalised against the previous n).  A sign change of sigma between two accepted points is refined
by Newton on the system 'ET' and certified by Krawczyk.  The tracker itself is not certified (only an ET point is).
usage: s7_et_arc.py CERT_JSON DIR NSTEPS [--tag TAG] [--tmax SECONDS] [--h0 step] [--hmax step]
"""
import sys, os, json, time, math
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import flint
from flint import fmpq, arb, arb_mat
import m65_et as E

HERE = os.path.dirname(os.path.abspath(__file__))
PREC = 500
N = 58


def main():
    a = sys.argv[1:]
    opt = {}
    for key in ('--tag', '--tmax', '--h0', '--hmax'):
        if key in a:
            k = a.index(key)
            opt[key] = a[k + 1]
            a = a[:k] + a[k + 2:]
    d = json.load(open(a[0])); d2 = json.load(open(a[0].replace('.json', '_cert2.json')))
    direction = int(a[1]); nsteps = int(a[2])
    tag = opt.get('--tag', os.path.basename(a[0])[5:-5] + ('_p' if direction > 0 else '_m'))
    tmax = float(opt.get('--tmax', 1500)); hstep = float(opt.get('--h0', 0.01)); hmax = float(opt.get('--hmax', 0.08))
    log = open(os.path.join(HERE, 'runs', 'etarc_%s.txt' % tag), 'a')

    def out(s):
        print(s, flush=True)
        log.write(s + '\n'); log.flush()
    t00 = time.time()
    c00 = time.process_time()
    flint.ctx.prec = PREC
    Mo = E.Model()
    base = [Fraction(v) for v in d['base']]; dirv = [Fraction(v) for v in d['dir']]
    tmid = (Fraction(d2['t1']) + Fraction(d2['t2'])) / 2
    h, g, s = [b + tmid * dd for b, dd in zip(base, dirv)]
    y = [E.F2q(Fraction(v)) for v in d['x_mid']]
    hq, gq, sq = E.F2q(h), E.F2q(g), E.rnd(E.F2q(s), PREC)
    harb = arb(hq)
    n0, S, e = Mo.null_vector([arb(x) for x in y], harb, arb(gq), arb(sq))
    nq = [E.a2q(x) for x in n0]
    mx = max(abs(x) for x in nq)
    nq = [x / mx for x in nq]

    def cvec_of(nq_):
        nn = sum((x * x for x in nq_), fmpq(0))
        return [arb(x / nn) for x in nq_]
    cvec = cvec_of(nq)
    z, conv, its, err = E.newton(lambda zz: Mo.sys_H(zz, harb, arb(gq), cvec), list(y) + nq + [sq], prec=PREC, tol=1e-60, maxit=12)
    assert conv
    z = z + [gq]
    out('# s7_et_arc %s dir %+d: start (g, s) = (%s, %.15f); %s' % (a[0], direction, g, E.qfl(z[56]), time.strftime('%Y-%m-%d %H:%M')))

    def FJ(zq, cv):
        return Mo.sys_Hg([arb(x) for x in zq], harb, cv)

    lev = [int(Mo.QM.names[i][1]) for i in Mo.U]
    groups = {}
    for k_, L in enumerate(lev):
        groups.setdefault(L, []).append(k_)

    def scales(zq):
        """y: the largest |y_j| of the same level; n: the largest |n_c|; s, g: max(|.|, 1/10).  (A relative scale per
        coordinate makes the arclength blow up whenever one coordinate crosses zero.)"""
        sc = [None] * N
        for L, ks in groups.items():
            m = max(abs(zq[k_]) for k_ in ks)
            for k_ in ks:
                sc[k_] = max(m, fmpq(1, 10 ** 40))
        mn = max(abs(zq[c]) for c in range(28, 56))
        for c in range(28, 56):
            sc[c] = mn
        sc[56] = max(abs(zq[56]), fmpq(1, 10))
        sc[57] = max(abs(zq[57]), fmpq(1, 10))
        return sc

    def tangent(J, sc, prev):
        A = [[J[r][c] * arb(sc[c]) for c in range(N)] for r in range(N - 1)] + [[arb(p) for p in prev]]
        t = arb_mat(A).solve(arb_mat([[arb(0)] for _ in range(N - 1)] + [[arb(1)]]), nonstop=True)
        tv = [float(t[c, 0].mid()) for c in range(N)]
        nrm = math.sqrt(sum(x * x for x in tv))
        if not nrm == nrm or nrm == 0 or nrm == float('inf'):
            return None
        return [x / nrm for x in tv]

    def sigma_of(zq, info):
        v = info['v']
        k = (arb(zq[54]), arb(zq[55]))
        det = v[0] * k[1] - v[1] * k[0]
        sg = det / ((v[0] ** 2 + v[1] ** 2).sqrt() * (k[0] ** 2 + k[1] ** 2).sqrt())
        return float(sg.mid())

    R, J, info = FJ(z, cvec)
    sc = scales(z)
    init = [0.0] * N
    init[57] = float(direction)
    tv = tangent(J, sc, init)
    sg = sigma_of(z, info)
    g0f, s0f = E.qfl(z[57]), E.qfl(z[56])
    out('step 0: g = %.8f s = %.10f sigma = %+.6f' % (g0f, s0f, sg))
    path = [(g0f, s0f, sg)]
    found = None
    nacc = 0
    for step in range(nsteps):
        if time.process_time() - c00 > tmax:
            out('time limit')
            break
        zp = [E.rnd(z[c] + E.F2q(Fraction(hstep * tv[c])) * sc[c], PREC) for c in range(N)]
        # corrector
        w = list(zp)
        okc = False
        for it in range(10):
            R, J, info = FJ(w, cvec)
            A = arb_mat([[J[r][c] * arb(sc[c]) for c in range(N)] for r in range(N - 1)] + [[arb(x) for x in tv]])
            off = sum((arb(tv[c]) * arb((w[c] - zp[c]) / sc[c]) for c in range(N)), arb(0))
            dz = A.solve(arb_mat([[-f] for f in R] + [[-off]]), nonstop=True)
            try:
                nd = max(abs(float(dz[c, 0].mid())) for c in range(N))
            except Exception:
                nd = float('nan')
            if not nd == nd or nd > 0.3:
                break
            w = [E.rnd(w[c] + E.a2q(dz[c, 0]) * sc[c], PREC) for c in range(N)]
            if nd < 1e-35:
                okc = True
                break
        if not okc:
            hstep /= 2
            if hstep < 1e-8:
                out('step size underflow at step %d' % step)
                break
            continue
        R, J, info = FJ(w, cvec)
        scn = scales(w)
        prev = [tv[c] * float(sc[c] / scn[c]) for c in range(N)]
        tn = tangent(J, scn, prev)
        if tn is None:
            hstep /= 2
            continue
        cosang = sum(p * q for p, q in zip(prev, tn)) / math.sqrt(sum(p * p for p in prev))
        if cosang < 0.85:
            hstep /= 2
            if hstep < 1e-8:
                out('step size underflow (turning) at step %d' % step)
                break
            continue
        sgn = sigma_of(w, info)
        gf, sf = E.qfl(w[57]), E.qfl(w[56])
        nacc += 1
        if nacc % 10 == 0 or sgn * sg < 0:
            out('step %d (acc %d): g = %.8f s = %.10f sigma = %+.6f  q = %.5f  g*v = %.4f  max|y| = %.2e  h = %.3g  (%.0fs cpu)'
                % (step, nacc, gf, sf, sgn, float(info['q'].mid()), gf * (gf - 4 * float(h) + 4 * sf),
                   max(abs(E.qfl(x)) for x in w[:28]), hstep, time.process_time() - c00))
        path.append((gf, sf, sgn))
        if sgn * sg < 0:
            out('SIGN CHANGE of sigma between (g, s) = (%.8f, %.8f) and (%.8f, %.8f)' % (path[-2][0], path[-2][1], gf, sf))
            found = (z, sg, w, sgn)
            break
        z, sc, tv, sg = w, scn, tn, sgn
        cvec = cvec_of(z[28:56])           # renormalise against the current n (c.n = 1 still holds)
        if it <= 5:
            hstep = min(hstep * 1.5, hmax)
        if nacc > 20 and abs(gf - g0f) < 2e-3 * abs(g0f) and abs(sf - s0f) < 2e-3 * abs(s0f):
            out('returned to the start point: closed curve after %d accepted steps' % nacc)
            break
        if not (0.05 < abs(gf) < 80) or not (1e-3 < abs(sf) < 80):
            out('left the box at (g, s) = (%.6f, %.6f)' % (gf, sf))
            break
    res = dict(cert=a[0], dir=direction, path=path)
    if found:
        za, sa, zb, sb = found
        lam = sa / (sa - sb)
        lq = E.F2q(Fraction(lam))
        zi = [E.rnd(x + lq * (yb - x), PREC) for x, yb in zip(za, zb)]
        yy, nn, ss, gi = zi[:28], zi[28:56], zi[56], zi[57]
        R, J, info = FJ(zi, cvec)
        v = info['v']
        kk = (arb(nn[26]), arb(nn[27]))
        lam2 = (v[0] * kk[0] + v[1] * kk[1]) / (kk[0] ** 2 + kk[1] ** 2)
        w0 = [E.a2q(lam2 * arb(x)) for x in nn[:26]]
        zet = yy + w0 + [gi, ss]
        zet, conv, its, err = E.newton(lambda zz: Mo.sys_ET(zz, harb), zet, prec=PREC, tol=1e-60, maxit=40, verbose=True)
        out('Newton on ET: converged %s (%d its, %.1e); (g, s) = (%.15f, %.15f)' % (conv, its, err, E.qfl(zet[54]), E.qfl(zet[55])))
        if conv:
            zet, conv2, its2, err2 = E.newton(lambda zz: Mo.sys_ET(zz, harb), zet, prec=3600, tol=1e-700, maxit=12)
            ok, marg = E.krawczyk(lambda zz: Mo.sys_ET(zz, harb), zet, rho_bits=500, prec=3600)
            flint.ctx.prec = 3600
            R, J, info = Mo.sys_ET([arb(x) for x in zet], harb)
            gg, ss2 = E.qfl(zet[54]), E.qfl(zet[55])
            gv = gg * (gg - 4 * float(h) + 4 * ss2)
            out('E_T(R) point: (h, g, s) = (%s, %.25f, %.25f); g*v = %.6f (%s); q = %s; v = (%s, %s); max |y| = %.3e; '
                'Krawczyk %s (max margin %.2e)' % (h, gg, ss2, gv, 'ell' if gv > 0 else 'hyp', info['q'].str(15, radius=False),
                                                  info['v'][0].str(12, radius=False), info['v'][1].str(12, radius=False),
                                                  max(abs(E.qfl(x)) for x in zet[:28]), 'PASS' if ok else 'FAIL', max(marg)))
            res['ET'] = dict(h=str(h), g=gg, s=ss2, gv=gv, krawczyk=ok, max_margin=max(marg), rho_bits=500, prec=3600,
                             z=[str(Fraction(int(E.rnd(x, 1200).p), int(E.rnd(x, 1200).q))) for x in zet])
    json.dump(res, open(os.path.join(HERE, 'runs', 'etarc_%s.json' % tag), 'w'))
    out('# done %.0fs cpu, %d accepted steps' % (time.process_time() - c00, nacc))


if __name__ == '__main__':
    main()
