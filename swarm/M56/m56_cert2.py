"""M56 certificate, stage 2 (high precision): from the bracket of m56_cert.py (runs/cert_*.json) refine the t-interval
around the zero of D(x(t)) by regula falsi (Illinois) to width WIDTH, then certify with interval arithmetic (arb,
PREC bits):
  (a) Krawczyk at fixed t1 and t2: unique solutions x(t1), x(t2) of the 28 even conditions in tiny boxes;
  (b) Krawczyk on X x T, T = [t1, t2] as an interval: for every t in T a unique solution x(t) in X, so t -> x(t) is a
      continuous curve of real invariant stage-9 jets (free coordinates 0) joining x(t1) and x(t2);
  (c) sign D(x(t1)) = - sign D(x(t2)) (balls excluding 0) and dCI on X x T excludes 0;
  => det S = D / dCI vanishes at x(t*) for some t* in T (intermediate value theorem), i.e. rank M(y) <= 27: the real
     invariant stage-9 jet y = x(t*) over (h, g, s)(t*) is NOT transversally rigid (given rank C <= 26 identically).
usage: m56_cert2.py CERT_JSON [PREC] [LOG10_WIDTH]
"""
import sys, os, time, json
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import flint
PREC = int(sys.argv[2]) if len(sys.argv) > 2 else 2000
flint.ctx.prec = PREC
from flint import fmpq, fmpz, arb, arb_mat
import m56_track as T
T.PREC = PREC
flint.ctx.prec = PREC
import m56_cert as C


def main():
    t00 = time.time()
    d = json.load(open(sys.argv[1]))
    lw = int(sys.argv[3]) if len(sys.argv) > 3 else 150
    base = [Fraction(v) for v in d['base']]; dirv = [Fraction(v) for v in d['dir']]
    QM = T.QModel()
    seg = T.Segment(QM, base, dirv)
    t1, t2 = T.F2q(Fraction(d['t1'])), T.F2q(Fraction(d['t2']))
    xm = [T.rnd(T.F2q(Fraction(v))) for v in d['x_mid']]
    tmid = T.rnd((t1 + t2) / 2)
    tol = 1e-300          # float: corrections below 1e-308 read as 0

    def solve(x0, t):
        x, its, err = seg.newton_t(x0, t, tol=tol, maxit=30)
        if not err < tol:
            raise SystemExit('Newton failed at t = %s (err %.1e)' % (float(t), err))
        return x

    def Dval(x, t):
        D, dCI, dS, kap = QM.dets(QM.vals(x, seg.prm(t)))
        return D, dCI

    xm = solve(xm, tmid)
    # secant predictor from xm with the tangent dx/dt (finite difference of two solutions)
    x1 = solve(xm, t1); x2 = solve(xm, t2)
    D1, c1 = Dval(x1, t1); D2, c2 = Dval(x2, t2)
    print('PREC %d: D(t1) %s, D(t2) %s, dCI %s %s (%.0fs)' % (PREC, D1.str(5), D2.str(5), c1.str(5), c2.str(5), time.time() - t00), flush=True)
    assert T.sgn(D1) * T.sgn(D2) == -1 and T.sgn(c1) == T.sgn(c2) != 0
    # Illinois on phi(t) = D(x(t))
    a, b, xa, xb, fa, fb = t1, t2, x1, x2, D1, D2
    side = 0
    it = 0
    while b - a > fmpq(1, 10 ** lw):
        it += 1
        fam, fbm = T.a2q(fa), T.a2q(fb)
        c = T.rnd((a * fbm - b * fam) / (fbm - fam))
        if not (a < c < b):
            c = T.rnd((a + b) / 2)
        w = (c - a) / (b - a)
        xp = [T.rnd(u + w * (v - u)) for u, v in zip(xa, xb)]
        xc = solve(xp, c)
        fc, cc = Dval(xc, c)
        if T.sgn(cc) != T.sgn(c1):
            raise SystemExit('dCI changed sign')
        if T.sgn(fc) == T.sgn(fa):
            a, xa, fa = c, xc, fc
            if side == -1:
                fb = fb / 2
            side = -1
        else:
            b, xb, fb = c, xc, fc
            if side == 1:
                fa = fa / 2
            side = 1
        if it % 5 == 0:
            print('  Illinois it %d: width %.2e (%.0fs)' % (it, float(b - a), time.time() - t00), flush=True)
        if it > 400:
            raise SystemExit('no convergence')
    t1, t2, x1, x2 = a, b, xa, xb
    D1, c1 = Dval(x1, t1); D2, c2 = Dval(x2, t2)
    print('bracket width %.2e after %d iterations: t in [%s ...]; D(t1) %s, D(t2) %s (%.0fs)' % (float(t2 - t1), it, str(float(t1)), D1.str(5), D2.str(5), time.time() - t00), flush=True)
    AE = C.ArbEval(QM)
    sc = QM.scales(x1)
    rpt = fmpq(1, 10 ** int(PREC * 0.30103 * 0.5))
    ok1, X1, K1, w1 = C.krawczyk(QM, AE, seg, x1, arb(t1), rpt, sc)
    ok2, X2, K2, w2 = C.krawczyk(QM, AE, seg, x2, arb(t2), rpt, sc)
    print('Krawczyk at t1: %s; at t2: %s (point radius %.0e) (%.0fs)' % (ok1, ok2, float(rpt), time.time() - t00), flush=True)
    tmid = T.rnd((t1 + t2) / 2)
    xm = solve(x1, tmid)
    Tint = arb(tmid) + arb(0, (t2 - t1) / 2 * fmpq(11, 10))
    okT = False
    for e in [lw - 10, lw - 8, lw - 12, lw - 5, lw - 15, lw - 20]:
        R = fmpq(1, 10 ** e)
        okT, XT, KT, wT = C.krawczyk(QM, AE, seg, xm, Tint, R, sc)
        print('Krawczyk on X x T (scaled radius 1e-%d): %s (%.0fs)' % (e, okT, time.time() - t00), flush=True)
        if okT:
            break
    inside = okT and all(XT[k].contains(K1[k, 0]) and XT[k].contains(K2[k, 0]) for k in range(28))
    prm1 = [arb(b_) + arb(t1) * arb(d_) for b_, d_ in zip(seg.base, seg.dirv)]
    prm2 = [arb(b_) + arb(t2) * arb(d_) for b_, d_ in zip(seg.base, seg.dirv)]
    E1, e1 = C.detD_dCI(QM, AE.M_at(AE.powers(C.vals_arb(QM, [K1[k, 0] for k in range(28)], prm1))))
    E2, e2 = C.detD_dCI(QM, AE.M_at(AE.powers(C.vals_arb(QM, [K2[k, 0] for k in range(28)], prm2))))
    prmT = [arb(b_) + Tint * arb(d_) for b_, d_ in zip(seg.base, seg.dirv)]
    ET, eT = C.detD_dCI(QM, AE.M_at(AE.powers(C.vals_arb(QM, XT, prmT)))) if okT else (None, None)
    print('endpoint enclosures inside X: %s' % inside)
    print('D on the box at t1: %s; at t2: %s' % (E1.str(8, radius=True), E2.str(8, radius=True)))
    print('dCI on X x T: %s' % (eT.str(8, radius=True) if eT is not None else None))
    cert = bool(ok1 and ok2 and okT and inside and T.sgn(E1) * T.sgn(E2) == -1 and eT is not None and T.sgn(eT) != 0)
    s1, s2 = seg.prm(t1)[2], seg.prm(t2)[2]
    print('CERTIFIED: %s; (h, g) = (%s, %s), s* in [%s, %s] (width %.1e) (%.0fs)' % (cert, d['base'][0], d['base'][1], float(min(s1, s2)), float(max(s1, s2)), float(abs(s2 - s1)), time.time() - t00), flush=True)
    out = dict(src=sys.argv[1], prec=PREC, t1=str(t1), t2=str(t2), s1=str(s1), s2=str(s2), krawczyk_t1=ok1, krawczyk_t2=ok2,
               krawczyk_T=okT, inside=inside, D1=E1.str(10, radius=True), D2=E2.str(10, radius=True),
               dCI_T=eT.str(10, radius=True) if eT is not None else None, certified=cert, seconds=round(time.time() - t00))
    with open(sys.argv[1].replace('.json', '_cert2.json'), 'w') as fh:
        json.dump(out, fh)


if __name__ == '__main__':
    main()
