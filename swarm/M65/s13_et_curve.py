"""M65 s13: a short walk along the real curve E_T(R) from the certified point (runs/etcert_*.json), by natural-
parameter continuation in h of the system 'ET' (m65_et.py; secant predictor, Newton at 400 bits; NOT certified), and
at every step the same jet in CORE10 (Newton on the 5 x 5 stage-9 core from the previous CORE10 point; the match
nr2 = q/2, ni2 = -r/2 is printed) with the signs of the five informative stage-10 rows.
Purpose: is E_T(R) really a curve, does it stay in D_ell, and how do the remaining stage-10 functions behave on it
(a sign change of a row on E_T(R) is a real jet where v in Pi and that row vanishes).
usage: s13_et_curve.py ETCERT_JSON X_CORE10(5 comma-separated) DH NSTEPS [--tag TAG]
"""
import sys, os, json, time
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import flint
from flint import fmpq, arb
import m65_et as E
import m65_core as MC

HERE = os.path.dirname(os.path.abspath(__file__))
PREC = 400


def main():
    a = sys.argv[1:]
    tag = 'curve'
    if '--tag' in a:
        k = a.index('--tag'); tag = a[k + 1]; a = a[:k] + a[k + 2:]
    d = json.load(open(a[0]))
    x = [MC.F2q(Fraction(v)) for v in a[1].split(',')]
    dh0 = Fraction(a[2]); nsteps = int(a[3])
    log = open(os.path.join(HERE, 'runs', 'etcurve_%s.txt' % tag), 'a')

    def out(s):
        print(s, flush=True)
        log.write(s + '\n'); log.flush()
    flint.ctx.prec = PREC
    Mo = E.Model()
    core = MC.Core()
    z = [E.F2q(Fraction(v)) for v in d['z']]
    h = E.F2q(Fraction(d['h']))
    out('# s13_et_curve %s, dh %s, %d steps; %s' % (a[0], dh0, nsteps, time.strftime('%Y-%m-%d %H:%M')))

    def report(h, z, x):
        flint.ctx.prec = PREC
        R, J, info = Mo.sys_ET([arb(v) for v in z], arb(h))
        g, s = z[54], z[55]
        q = info['q']
        r = arb(Mo.QM.rpoly(*Mo.QM.vals(z[:28], [h, g, s])))
        S = MC.System(core, (), (), {'h': MC.q2F(h), 'g': MC.q2F(g), 's': MC.q2F(s)})
        x2, conv, its, err = S.newton(x, prec=PREC, tol=1e-50, maxit=30)
        flint.ctx.prec = PREC
        full = [arb(c) for c in S.full(x2)]
        sg = ''
        rel = []
        for j in MC.INFO:
            val, _ = core.FP[j].eval(full, deriv=False)
            sc, _ = core.FA[j].eval([abs(c) for c in full], deriv=False)
            sg += '+' if val > 0 else ('-' if val < 0 else '0')
            rel.append(MC.alog10(val) - MC.alog10(sc))
        hf, gf, sf = E.qfl(h), E.qfl(g), E.qfl(s)
        gv = gf * (gf - 4 * hf + 4 * sf)
        m1 = abs(MC.qf(x2[2]) - float(q.mid()) / 2); m2 = abs(MC.qf(x2[4]) + float(r.mid()) / 2)
        out('h = %.5f  g = %.8f  s = %.8f  g*v = %8.3f %s  v = (%.4f, %.4f)  max|y| = %.1e  CORE10: conv %s, |nr2 - q/2| = %.1e, '
            '|ni2 + r/2| = %.1e, rows[8,5,9,6,17] signs %s, log10 rel %s'
            % (hf, gf, sf, gv, 'ell' if gv > 0 else 'HYP', float(info['v'][0].mid()), float(info['v'][1].mid()),
               max(abs(E.qfl(v)) for v in z[:28]), conv, m1, m2, sg, ' '.join('%.0f' % t for t in rel)))
        return x2, sg, conv and m1 < 1e-20 and m2 < 1e-20

    x0, sg0, ok = report(h, z, x)
    for direction in (1, -1):
        hc, zc, xc, sgc = h, list(z), list(x0), sg0
        zprev = hprev = xprev = None
        dh = E.F2q(dh0 * direction)
        n = 0
        while n < nsteps:
            hn = hc + dh
            if zprev is not None:
                wgt = (hn - hc) / (hc - hprev)
                zp = [E.rnd(zi + wgt * (zi - zo), PREC) for zi, zo in zip(zc, zprev)]
            else:
                zp = list(zc)
            zn, conv, its, err = E.newton(lambda zz: Mo.sys_ET(zz, arb(hn)), zp, prec=PREC, tol=1e-50, maxit=10)
            if not conv or abs(E.qfl(zn[54] - zc[54])) > 0.5 or abs(E.qfl(zn[55] - zc[55])) > 0.5:
                dh = dh / 2
                if abs(E.qfl(dh)) < 1e-6:
                    out('   step underflow at h = %.6f (fold in h or singular point); stop this direction' % E.qfl(hc))
                    break
                continue
            xp = xc if xprev is None else [MC.rnd(xi + wgt * (xi - xo), PREC) for xi, xo in zip(xc, xprev)]
            xn, sgn, ok = report(hn, zn, xp)
            if not ok and abs(E.qfl(dh)) > 1e-6:
                dh = dh / 2
                continue
            if not ok:
                out('   CORE10 match lost; stop this direction')
                break
            if sgn != sgc:
                out('   SIGN PATTERN CHANGE of the stage-10 rows on E_T(R): %s -> %s between h = %.6f and %.6f' % (sgc, sgn, E.qfl(hc), E.qfl(hn)))
            zprev, hprev, xprev, hc, zc, xc, sgc = zc, hc, xc, hn, zn, xn, sgn
            n += 1
            if its <= 6 and abs(E.qfl(dh)) < 0.02:
                dh = dh * fmpq(3, 2)
            gf, sf = E.qfl(zn[54]), E.qfl(zn[55])
            if abs(gf) < 1e-3 or abs(sf) < 1e-3 or abs(gf) > 80 or abs(sf) > 80 or abs(E.qfl(hn)) > 40:
                out('   left the box; stop this direction')
                break
    out('# done')


if __name__ == '__main__':
    main()
