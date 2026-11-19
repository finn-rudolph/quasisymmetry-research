"""M56 certificate: a REAL zero of det S on a real invariant stage-9 jet, by interval arithmetic (arb) on the Q-model.

Segment (h, g, s) = base + t dir.  Steps:
 1. from start point K of START_JSON (at t = 0) natural-parameter continuation (Newton at fixed t, exact evaluation)
    to the bracket [TA, TB]; bisection on the sign of D = det [C_I | c_P | c_u] (with dCI = det C_{J,I} of fixed sign)
    to a t-interval [t1, t2] of width WIDTH;
 2. Krawczyk at fixed t1 and at fixed t2 (tiny boxes): unique solution x(t1), x(t2) of the 28 even conditions;
 3. Krawczyk on X x T, T = [t1, t2] (t an interval): for every t in T a unique solution x(t) in X, so x(t) is a
    continuous real curve of real invariant stage-9 jets (free coordinates 0); the boxes of step 2 lie in X;
 4. signs of D at the boxes of step 2 (arb, must exclude 0) are opposite, and dCI on all of X x T excludes 0:
    det S = D / dCI changes sign along x(t), so det S(x(t*)) = 0 for some t* in T (intermediate value theorem).
 5. at the located point (numerical): the kernel direction of S (Pi(y)) against v(y) = (q + 4hs, -q + (g - 4h)s), exact
    rank of C at a rational point next to it.
usage: m56_cert.py h0 g0 s0 dh dg ds START_JSON K TA TB
"""
import sys, os, time, json
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import flint
from flint import fmpq, fmpz, arb, arb_mat, fmpq_mat
import m56_track as T

WIDTH = Fraction(1, 10 ** 12)


class ArbEval:
    """interval evaluation of the model's polynomials at arb vectors"""
    def __init__(self, QM):
        self.QM = QM
        conv = lambda f: [(arb(c), [(i, e) for i, e in enumerate(m) if e]) for m, c in zip(f.monoms(), f.coeffs())]
        self.F = [conv(f) for f in QM.F]
        self.dU = [[(c, conv(g)) for c, g in row] for row in QM.dU]
        self.odd = [[(c, conv(f)) for c, f in row] for row in QM.odd]
        self.maxdeg = [0] * len(QM.names)
        for f in QM.F + [g for row in QM.dU for c, g in row] + [f for row in QM.odd for c, f in row]:
            for i, d in enumerate(f.degrees()):
                self.maxdeg[i] = max(self.maxdeg[i], d)

    def powers(self, v):
        return [[arb(1)] + [v[i] ** e for e in range(1, self.maxdeg[i] + 1)] if self.maxdeg[i] else [arb(1)] for i in range(len(v))]

    @staticmethod
    def ev(terms, pw):
        tot = arb(0)
        for c, fac in terms:
            t = c
            for i, e in fac:
                t = t * pw[i][e]
            tot += t
        return tot

    def F_at(self, pw):
        return [self.ev(f, pw) for f in self.F]

    def JU_at(self, pw):
        J = [[arb(0)] * 28 for _ in range(28)]
        for r, row in enumerate(self.dU):
            for c, g in row:
                J[r][c] = self.ev(g, pw)
        return J

    def M_at(self, pw):
        M = [[arb(0)] * 32 for _ in range(28)]
        for r, row in enumerate(self.odd):
            for c, f in row:
                M[r][c] = self.ev(f, pw)
        return M


def vals_arb(QM, xs, prm):
    v = [arb(0)] * len(QM.names)
    for k, i in enumerate(QM.U):
        v[i] = xs[k]
    for k, i in enumerate(QM.ip):
        v[i] = prm[k]
    return v


def krawczyk(QM, AE, seg, m, Tint, r, sc):
    """m: 28 fmpq (approximate solution at the midpoint of Tint); Tint: arb (t-interval or point); box X = m + sc [-r, r].
    Returns (ok, X, K) with ok iff K subset of the interior of X."""
    prm = [arb(b) + Tint * arb(d) for b, d in zip(seg.base, seg.dirv)]
    X = [arb(m[k]) + arb(0, r * sc[k]) for k in range(28)]
    # F at the point m with the parameter interval
    pwm = AE.powers(vals_arb(QM, [arb(mk) for mk in m], prm))
    Fm = AE.F_at(pwm)
    # Y ~ inverse of J_U at the point (midpoint matrix)
    tm = arb(Tint.mid())
    prm0 = [arb(b) + tm * arb(d) for b, d in zip(seg.base, seg.dirv)]
    J0 = AE.JU_at(AE.powers(vals_arb(QM, [arb(mk) for mk in m], prm0)))
    Y = arb_mat([[J0[i][j].mid() for j in range(28)] for i in range(28)]).inv()
    Y = arb_mat([[Y[i, j].mid() for j in range(28)] for i in range(28)])
    JX = AE.JU_at(AE.powers(vals_arb(QM, X, prm)))
    YJ = Y * arb_mat(JX)
    Id = arb_mat([[arb(1) if i == j else arb(0) for j in range(28)] for i in range(28)])
    dX = arb_mat([[X[k] - arb(m[k])] for k in range(28)])
    K = arb_mat([[arb(m[k])] for k in range(28)]) - Y * arb_mat([[f] for f in Fm]) + (Id - YJ) * dX
    ok = True
    worst = 0.0
    for k in range(28):
        lo_in = (K[k, 0] - X[k]).mid()  # not used
        # strict interior: |K - m| + rad(K) < r sc
        dev = abs(K[k, 0] - arb(m[k]))
        bound = arb(r * sc[k])
        if not (dev < bound):
            ok = False
        q = float((dev / bound).mid()) if True else 0
        worst = max(worst, q)
    return ok, X, K, worst


def detD_dCI(QM, M):
    cols = QM.I + [30, 31]
    rows = QM.J + QM.Jc
    D = arb_mat([[M[r][c] for c in cols] for r in rows]).det()
    dCI = arb_mat([[M[r][c] for c in QM.I] for r in QM.J]).det()
    return D, dCI


def main():
    a = sys.argv[1:]
    base = [Fraction(v) for v in a[0:3]]; dirv = [Fraction(v) for v in a[3:6]]
    spath = a[6]; K0 = int(a[7]); TA = Fraction(a[8]); TB = Fraction(a[9])
    t00 = time.time()
    QM = T.QModel()
    seg = T.Segment(QM, base, dirv)
    pts, hgs = T.start_points(QM, spath)
    x, its, err = seg.newton_t(pts[K0], fmpq(0))
    print('start %d polished (%d its, %.1e); q = %.4f' % (K0, its, err, T.q2f(QM.qr(QM.vals(x, seg.prm(fmpq(0))))[0])), flush=True)

    def sgnD(x, t):
        D, dCI, dS, kap = QM.dets(QM.vals(x, seg.prm(t)))
        return T.sgn(D), T.sgn(dCI), kap

    def step_to(x, t, t_new, xprev=None, tprev=None):
        """natural-parameter step with a secant predictor; Newton at fixed t_new"""
        if xprev is not None:
            w = (t_new - t) / (t - tprev)
            xp = [T.rnd(xi + w * (xi - xo)) for xi, xo in zip(x, xprev)]
        else:
            xp = x
        x2, its, err = seg.newton_t(xp, t_new, tol=1e-40, maxit=12)
        return x2, its, err

    # 1. continuation to TA
    t = fmpq(0); xprev = tprev = None
    dt = Fraction(1, 2000)
    sgn0 = sgnD(x, t)
    print('t = 0: sign D %+d, sign dCI %+d, kappa %.2e' % sgn0, flush=True)
    while t < T.F2q(TA):
        tn = min(t + T.F2q(dt), T.F2q(TA))
        x2, its, err = step_to(x, t, tn, xprev, tprev)
        if its >= 12 or not err < 1e-30:
            dt /= 2
            if dt < Fraction(1, 10 ** 9):
                raise SystemExit('continuation stalled at t = %s' % float(t))
            continue
        xprev, tprev, x, t = x, t, x2, tn
        s_ = sgnD(x, t)
        if s_[0] != sgn0[0] or s_[1] != sgn0[1]:
            print('sign change before TA at t = %.6f: %s -> %s' % (float(t), sgn0, s_), flush=True)
            sgn0 = s_
        if its <= 4:
            dt = min(dt * 1.5, Fraction(1, 200))
    print('reached TA = %s (%.0fs): signs %s' % (TA, time.time() - t00, sgnD(x, t)), flush=True)
    xa, ta = x, t
    xb, its, err = step_to(x, t, T.F2q(TB), xprev, tprev)
    k = 0
    while its >= 12 or not err < 1e-30:      # step to TB in pieces if needed
        k += 1
        tm = (t + T.F2q(TB)) / 2
        x, its2, err2 = step_to(x, t, tm)
        t = tm
        xb, its, err = step_to(x, t, T.F2q(TB))
        if k > 20:
            raise SystemExit('cannot reach TB')
    sa, sb = sgnD(xa, ta), sgnD(xb, T.F2q(TB))
    print('TA: sign D %+d, dCI %+d, kappa %.2e;  TB: sign D %+d, dCI %+d, kappa %.2e' % (sa + sb), flush=True)
    if sa[0] == sb[0] or sa[1] != sb[1]:
        raise SystemExit('no clean sign change of D in [TA, TB]')
    # bisection
    lo, hi, xlo, xhi = ta, T.F2q(TB), xa, xb
    while hi - lo > T.F2q(WIDTH):
        mid = T.rnd((lo + hi) / 2)
        xm, its, err = step_to(xlo, lo, mid)
        sm = sgnD(xm, mid)
        if sm[1] != sa[1]:
            raise SystemExit('dCI changed sign inside the bracket')
        if sm[0] == sa[0]:
            lo, xlo = mid, xm
        else:
            hi, xhi = mid, xm
    t1, t2 = lo, hi
    print('bracket: t in [%.15f, %.15f] (s in [%.15f, %.15f]) (%.0fs)' % (float(t1), float(t2), float(seg.prm(t2)[2]), float(seg.prm(t1)[2]), time.time() - t00), flush=True)
    x1, _, _ = seg.newton_t(xlo, t1, tol=1e-90, maxit=20)
    x2, _, _ = seg.newton_t(xhi, t2, tol=1e-90, maxit=20)
    # 2-4. certificate
    AE = ArbEval(QM)
    sc = QM.scales(x1)
    ok1, X1, K1, w1 = krawczyk(QM, AE, seg, x1, arb(t1), fmpq(1, 10 ** 70), sc)
    ok2, X2, K2, w2 = krawczyk(QM, AE, seg, x2, arb(t2), fmpq(1, 10 ** 70), sc)
    print('Krawczyk at t1: %s (worst ratio %.2e); at t2: %s (%.2e)' % (ok1, w1, ok2, w2), flush=True)
    tmid = T.rnd((t1 + t2) / 2)
    xm, _, _ = seg.newton_t(xlo, tmid, tol=1e-90, maxit=20)
    Tint = arb(tmid) + arb(0, (t2 - t1) / 2 * fmpq(101, 100))
    okT = False
    for R in [fmpq(1, 10 ** 9), fmpq(1, 10 ** 8), fmpq(1, 10 ** 7), fmpq(1, 10 ** 10)]:
        okT, XT, KT, wT = krawczyk(QM, AE, seg, xm, Tint, R, sc)
        print('Krawczyk on X x T (scaled radius %.0e): %s (worst ratio %.2e)' % (float(R), okT, wT), flush=True)
        if okT:
            break
    inside = okT and all(XT[k].contains(K1[k, 0]) and XT[k].contains(K2[k, 0]) for k in range(28))
    print('endpoint enclosures inside X: %s' % inside, flush=True)
    prm1 = [arb(b) + arb(t1) * arb(d) for b, d in zip(seg.base, seg.dirv)]
    prm2 = [arb(b) + arb(t2) * arb(d) for b, d in zip(seg.base, seg.dirv)]
    D1, c1 = detD_dCI(QM, AE.M_at(AE.powers(vals_arb(QM, [K1[k, 0] for k in range(28)], prm1))))
    D2, c2 = detD_dCI(QM, AE.M_at(AE.powers(vals_arb(QM, [K2[k, 0] for k in range(28)], prm2))))
    prmT = [arb(b) + Tint * arb(d) for b, d in zip(seg.base, seg.dirv)]
    DT, cT = detD_dCI(QM, AE.M_at(AE.powers(vals_arb(QM, XT, prmT)))) if okT else (None, None)
    print('D at x(t1): %s;  D at x(t2): %s' % (D1.str(5, radius=True), D2.str(5, radius=True)), flush=True)
    print('dCI at x(t1): %s; at x(t2): %s; on X x T: %s' % (c1.str(5, radius=True), c2.str(5, radius=True), cT.str(5, radius=True) if cT is not None else None), flush=True)
    cert = bool(ok1 and ok2 and okT and inside and T.sgn(D1) * T.sgn(D2) == -1 and T.sgn(cT) != 0)
    print('CERTIFIED real zero of det S on the curve over T: %s' % cert, flush=True)
    # 5. the located point
    v = QM.vals(xm, seg.prm(tmid))
    h_, g_, s_ = [float(p) for p in seg.prm(tmid)]
    Mq = QM.evalM(v)
    C = fmpq_mat([[Mq[r][c] for c in range(30)] for r in range(28)])
    rkC = C.rank()
    Mfull = fmpq_mat([[Mq[r][c] for c in range(32)] for r in range(28)])
    rkM = Mfull.rank()
    D, dCI, dS, kap = QM.dets(v)
    # kernel of S and v(y)
    cols = QM.I + [30, 31]
    CJI = arb_mat([[arb(Mq[r][c]) for c in QM.I] for r in QM.J])
    X_ = CJI.solve(arb_mat([[arb(Mq[r][c]) for c in (30, 31)] for r in QM.J]))
    S = [[arb(Mq[r][c]) - sum((arb(Mq[r][QM.I[k]]) * X_[k, j] for k in range(26)), arb(0)) for j, c in enumerate((30, 31))] for r in QM.Jc]
    q, r_ = QM.qr(v)
    qf = T.q2f(q)
    vv = (qf + 4 * h_ * s_, -qf + (g_ - 4 * h_ * s_ / s_ * s_ if False else (g_ - 4 * h_) * s_))
    import math
    k1 = (float(S[0][1].mid()), -float(S[0][0].mid())); k2 = (float(S[1][1].mid()), -float(S[1][0].mid()))
    kk = k1 if math.hypot(*k1) > math.hypot(*k2) else k2
    sinang = (vv[0] * kk[1] - vv[1] * kk[0]) / (math.hypot(*vv) * math.hypot(*kk))
    print('at t = %.15f, (h, g, s) = (%.6f, %.6f, %.15f): exact rank C = %d, rank M = %d (at the rational point, '
          'det S not exactly 0 there); kappa %.2e; q = %.6f, r = %.6f; v = (%.4f, %.4f); kernel of S ~ (%.4e, %.4e); '
          'sin(angle(v, Pi)) = %.4f' % (float(tmid), h_, g_, s_, rkC, rkM, float(kap.mid()), qf, T.q2f(r_), vv[0], vv[1], kk[0], kk[1], sinang), flush=True)
    out = dict(base=[str(b) for b in base], dir=[str(d) for d in dirv], start=K0, start_json=spath, t1=str(t1), t2=str(t2),
               s1=str(seg.prm(t1)[2]), s2=str(seg.prm(t2)[2]), krawczyk_t1=ok1, krawczyk_t2=ok2, krawczyk_T=okT, inside=inside,
               D1=D1.str(10, radius=True), D2=D2.str(10, radius=True), dCI_T=cT.str(10, radius=True) if cT is not None else None,
               certified=cert, rankC=rkC, rankM=rkM, q=qf, r=T.q2f(r_), v=vv, kernel=kk, sin_v_Pi=sinang,
               x_mid=[str(xi) for xi in xm], seconds=round(time.time() - t00))
    tag = 'cert_%s_%s_%s_%s_k%d' % tuple([str(b).replace('/', 'o').replace('-', 'm') for b in base] + [str(dirv[2]).replace('/', 'o').replace('-', 'm'), K0])
    with open(os.path.join(T.RUNS, tag + '.json'), 'w') as fh:
        json.dump(out, fh)
    print('written runs/%s.json (%.0fs)' % (tag, time.time() - t00), flush=True)


if __name__ == '__main__':
    main()
