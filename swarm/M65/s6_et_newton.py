"""M65 s6: direct damped Newton on the system 'ET' (m65_et.py: real jet with v in Pi; unknowns y, w, g, s at fixed h)
from a point of H_R: M56's certified zero of det S (CERT_JSON), or a point of a continuation path of s5 (the same
start, moved to g = G0 by s5's system 'H' first when --g0 is given).
usage: s6_et_newton.py CERT_JSON [--g0 G0] [--tag TAG] [--maxit N]
Output: runs/etn_<TAG>.txt (.json with the certified point if Krawczyk passes).
"""
import sys, os, json, time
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
    for key in ('--tag', '--g0', '--maxit'):
        if key in a:
            k = a.index(key)
            opt[key] = a[k + 1]
            a = a[:k] + a[k + 2:]
    d = json.load(open(a[0])); d2 = json.load(open(a[0].replace('.json', '_cert2.json')))
    tag = opt.get('--tag', os.path.basename(a[0])[5:-5])
    log = open(os.path.join(HERE, 'runs', 'etn_%s.txt' % tag), 'a')

    def out(s):
        print(s, flush=True)
        log.write(s + '\n'); log.flush()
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
    nn = sum((x * x for x in nq), fmpq(0))
    cvec = [arb(x / nn) for x in nq]
    z, conv, its, err = E.newton(lambda zz: Mo.sys_H(zz, harb, arb(gq), cvec), list(y) + nq + [sq], prec=PREC, tol=1e-60, maxit=12)
    out('# s6_et_newton %s: H point polished (%s, %d its): s = %.15f; %s' % (a[0], conv, its, E.qfl(z[56]), time.strftime('%Y-%m-%d %H:%M')))
    R, J, info = Mo.sys_H([arb(x) for x in z], harb, arb(gq), cvec)
    v = info['v']
    kk = (arb(z[54]), arb(z[55]))
    lam2 = (v[0] * kk[0] + v[1] * kk[1]) / (kk[0] ** 2 + kk[1] ** 2)
    w0 = [E.a2q(lam2 * arb(x)) for x in z[28:54]]
    zet = z[:28] + w0 + [gq, z[56]]
    t0 = time.time()
    zet, conv, its, err = E.newton(lambda zz: Mo.sys_ET(zz, harb), zet, prec=PREC, tol=1e-60, maxit=int(opt.get('--maxit', 80)), verbose=True)
    gg, ss = E.qfl(zet[54]), E.qfl(zet[55])
    out('Newton on ET from (g, s) = (%s, %.6f): converged %s (%d its, |dz| %.2e); at (g, s) = (%.15f, %.15f); %.0fs'
        % (g, float(s), conv, its, err, gg, ss, time.time() - t0))
    if conv:
        zet, conv2, its2, err2 = E.newton(lambda zz: Mo.sys_ET(zz, harb), zet, prec=3600, tol=1e-700, maxit=12)
        ok, marg = E.krawczyk(lambda zz: Mo.sys_ET(zz, harb), zet, rho_bits=500, prec=3600)
        flint.ctx.prec = 3600
        R, J, info = Mo.sys_ET([arb(x) for x in zet], harb)
        gg, ss = E.qfl(zet[54]), E.qfl(zet[55])
        gv = gg * (gg - 4 * float(h) + 4 * ss)
        out('E_T(R) point: (h, g, s) = (%s, %.25f, %.25f); g*v = %.6f (%s); q = %s; v = (%s, %s); max |y| = %.3e; '
            'Krawczyk %s (max margin %.2e)' % (h, gg, ss, gv, 'ell' if gv > 0 else 'hyp', info['q'].str(15, radius=False),
                                              info['v'][0].str(12, radius=False), info['v'][1].str(12, radius=False),
                                              max(abs(E.qfl(x)) for x in zet[:28]), 'PASS' if ok else 'FAIL', max(marg)))
        json.dump(dict(h=str(h), g=gg, s=ss, gv=gv, krawczyk=ok, max_margin=max(marg), rho_bits=500, prec=3600,
                       z=[str(Fraction(int(E.rnd(x, 1200).p), int(E.rnd(x, 1200).q))) for x in zet]),
                  open(os.path.join(HERE, 'runs', 'etn_%s.json' % tag), 'w'))


if __name__ == '__main__':
    main()
