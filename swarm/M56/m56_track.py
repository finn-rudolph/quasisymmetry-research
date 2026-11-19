"""M56 tracker: real invariant stage-9 jets of (AX)(i) followed along a segment (h, g, s) = base + t dir, t in [0, 1],
by pseudo-arclength continuation of the real solution curve of the 28 even conditions in (28 even kernel coordinates,
t) (the five free coordinates e7_4, e8_0, e8_2, e8_5, e8_6 are 0, as in M40).  The model is M40's, lifted to Q with
(h, g, s) symbolic (runs/qmodel.pkl, m56_qmodel.py).  All polynomial evaluations are EXACT (fmpq_mpoly at the rational
(dyadic) point); linear algebra in arb at PREC bits.  Along each curve, at every accepted point:
    D   = det [C_I | c_P | c_u]   (28 x 28: 26 fixed odd kernel columns I, dP, du11; all rows),
    dCI = det C_{J,I}             (26 x 26: fixed rows J),
    det S = sgn * D / dCI  (2 x 2 Schur complement; S = 0-test of transversal rigidity: Pi(y) = 0 iff det S != 0,
    given rank C = 26).  A sign change of D without a sign change of dCI is a real zero of det S (a real point of H_R).
Folds of t along the curve (real discriminant points, two real jets merging) are passed (pseudo-arclength) and
recorded; the curve then continues as the partner branch.
usage: m56_track.py SEGNAME h0 g0 s0 dh dg ds START_JSON T_START BRANCHES [--maxsteps N]
    START_JSON: msolve file (invQ_*.json) at the slice t = T_START (0 or 1); BRANCHES: 'all' or comma list of indices
    (in the order of the file).  Output: runs/track_<SEGNAME>.jsonl (one record per branch).
"""
import sys, os, json, time, pickle, math
from fractions import Fraction
import flint
from flint import fmpq, fmpz, arb, arb_mat, fmpq_mat, fmpq_mpoly_ctx, Ordering

_HERE = os.path.dirname(os.path.abspath(__file__))
RUNS = os.path.join(_HERE, 'runs')
PREC = 400
flint.ctx.prec = PREC
FREE = ('e7_4', 'e8_0', 'e8_2', 'e8_5', 'e8_6')


def F2q(c):
    c = Fraction(c)
    return fmpq(c.numerator, c.denominator)


def a2q(a):
    """midpoint of an arb as an exact fmpq"""
    m, e = a.mid().man_exp()
    e = int(e)
    return fmpq(m * fmpz(2) ** e) if e >= 0 else fmpq(m, fmpz(2) ** (-e))


def rnd(x):
    """round an fmpq to PREC significant bits (dyadic)"""
    return a2q(arb(x))


def pow2(x):
    """the power of two >= |x| (|x| > 0), as an fmpq"""
    m, e = arb(abs(x)).mid().man_exp()
    k = int(e) + int(m).bit_length()
    return fmpq(fmpz(2) ** k) if k >= 0 else fmpq(1, fmpz(2) ** (-k))


def q2f(x):
    return float(Fraction(int(x.p), int(x.q))) if abs(x) < fmpq(10) ** 300 else float('inf')


def alog10(a):
    """log10 |a| for an arb (midpoint), None if 0"""
    m, e = a.mid().man_exp()
    if m == 0:
        return None
    m = int(m)
    return math.log10(abs(m)) + int(e) * math.log10(2)


class QModel:
    def __init__(self, path=os.path.join(RUNS, 'qmodel.pkl')):
        Q = pickle.load(open(path, 'rb'))
        self.names = Q['names']
        self.ctx = ctx = fmpq_mpoly_ctx.get(tuple(self.names), Ordering.degrevlex)
        mk = lambda d: ctx.from_dict({mon: F2q(c) for mon, c in d.items()})
        self.F = [mk(Q['inv'][lab]) for lab in Q['inv_labels']]
        self.U = [i for i, n in enumerate(self.names[:33]) if n not in FREE]
        assert len(self.U) == len(self.F) == 28
        self.ip = [self.names.index(n) for n in ('ph', 'pg', 'ps')]
        self.dU = [[(c, f.derivative(self.U[c])) for c in range(28)] for f in self.F]
        self.dU = [[(c, g) for c, g in row if not g.is_zero()] for row in self.dU]
        self.dP = [[f.derivative(k) for k in self.ip] for f in self.F]
        self.onames = Q['onames']
        self.olabels = Q['odd_labels']
        self.odd = [[(self.onames.index(n), mk(Q['odd'][(st, mon, n)])) for n in self.onames if (st, mon, n) in Q['odd']]
                    for st, mon in self.olabels]
        self.qpoly = 2 * mk(Q['ex']['u2_200'])
        self.rpoly = 2 * mk(Q['ex']['u1_200'])
        self.choose_IJ()
        lev = [int(self.names[i][1]) for i in self.U]
        self.lev_groups = {L: [k for k in range(28) if lev[k] == L] for L in set(lev)}

    def scales(self, x):
        """per-coordinate scales: the power of two >= max |x_j| over the level of x_i (at least 1e-30)"""
        sc = [None] * 28
        for L, ks in self.lev_groups.items():
            m = max(abs(x[k]) for k in ks)
            for k in ks:
                sc[k] = pow2(max(m, fmpq(1, 10 ** 30)))
        return sc

    # ---------------------------------------------------------------- exact evaluation
    def vals(self, x, prm):
        v = [fmpq(0)] * len(self.names)
        for k, i in enumerate(self.U):
            v[i] = x[k]
        for k, i in enumerate(self.ip):
            v[i] = prm[k]
        return v

    def evalF(self, v):
        return [f(*v) for f in self.F]

    def evalJ(self, v, dirv):
        """28 x 29 exact: [dF/dU | dF/dt] with t moving the parameters along dirv"""
        J = [[fmpq(0)] * 29 for _ in range(28)]
        for r in range(28):
            for c, g in self.dU[r]:
                J[r][c] = g(*v)
            J[r][28] = sum((self.dP[r][k](*v) * dirv[k] for k in range(3) if dirv[k] != 0), fmpq(0))
        return J

    def evalM(self, v):
        M = [[fmpq(0)] * 32 for _ in range(28)]
        for r, row in enumerate(self.odd):
            for c, f in row:
                M[r][c] = f(*v)
        return M

    def choose_IJ(self, seed=7):
        import random
        rnd = random.Random(seed)
        v = [fmpq(rnd.randint(-50, 50), rnd.randint(1, 9)) for _ in self.names]
        M = self.evalM(v)
        C = fmpq_mat([[M[r][c] for c in range(30)] for r in range(28)])
        R, rk = C.rref()
        assert rk == 26, rk
        piv = []
        for r in range(rk):
            piv.append(next(c for c in range(30) if R[r, c] != 0))
        self.I = piv
        CT = fmpq_mat([[M[r][c] for r in range(28)] for c in self.I])
        R2, rk2 = CT.rref()
        assert rk2 == 26
        self.J = [next(c for c in range(28) if R2[r, c] != 0) for r in range(26)]
        self.Jc = [r for r in range(28) if r not in self.J]

    def dets(self, v):
        """D, dCI, det S (arb) and kappa = |det S| / (|S00 S11| + |S01 S10|) in [0, 1]"""
        M = self.evalM(v)
        cols = self.I + [30, 31]
        rows = self.J + self.Jc
        A = arb_mat([[arb(M[r][c]) for c in cols] for r in rows])
        D = A.det()
        CJI = arb_mat([[arb(M[r][c]) for c in self.I] for r in self.J])
        dCI = CJI.det()
        X = CJI.solve(arb_mat([[arb(M[r][c]) for c in (30, 31)] for r in self.J]))
        S = [[arb(M[r][c]) - sum((arb(M[r][self.I[k]]) * X[k, j] for k in range(26)), arb(0)) for j, c in enumerate((30, 31))]
             for r in self.Jc]
        detS = S[0][0] * S[1][1] - S[0][1] * S[1][0]
        kap = abs(detS) / (abs(S[0][0] * S[1][1]) + abs(S[0][1] * S[1][0]))   # invariant under diagonal row/column scalings of S
        return D, dCI, detS, kap

    def qr(self, v):
        return self.qpoly(*v), self.rpoly(*v)


def sgn(a):
    if a > 0:
        return 1
    if a < 0:
        return -1
    return 0          # ball contains 0: undecided


class Segment:
    def __init__(self, QM, base, dirv):
        self.QM = QM
        self.base = [F2q(b) for b in base]
        self.dirv = [F2q(d) for d in dirv]

    def prm(self, t):
        return [b + t * d for b, d in zip(self.base, self.dirv)]

    def newton_t(self, x, t, tol=1e-60, maxit=40):
        """Newton in x at fixed t; returns (x, its, last correction (relative))"""
        QM = self.QM
        for it in range(maxit):
            v = QM.vals(x, self.prm(t))
            Fv = QM.evalF(v)
            J = QM.evalJ(v, self.dirv)
            sc = QM.scales(x)
            A = arb_mat([[arb(J[r][c] * sc[c]) for c in range(28)] for r in range(28)])
            b = arb_mat([[arb(-f)] for f in Fv])
            dz = A.solve(b, nonstop=True)
            dx = [a2q(dz[c, 0]) * sc[c] for c in range(28)]
            x = [rnd(xi + d) for xi, d in zip(x, dx)]
            err = max(abs(float(dz[c, 0].mid())) for c in range(28))
            if err < tol:
                return x, it + 1, err
        return x, maxit, err

    def tangent(self, x, t, prev, J=None):
        """unit tangent in scaled coordinates (scale sc), oriented by prev (unscaled 29-vector or None); J: a Jacobian
        at (or very near) the point, to save its evaluation"""
        QM = self.QM
        if J is None:
            v = QM.vals(x, self.prm(t))
            J = QM.evalJ(v, self.dirv)
        sc = QM.scales(x) + [fmpq(1)]
        rows = [[arb(J[r][c] * sc[c]) for c in range(29)] for r in range(28)]
        if prev is None:
            last = [arb(0)] * 28 + [arb(1)]
        else:
            pz = [arb(prev[c] / sc[c]) for c in range(29)]
            last = pz
        A = arb_mat(rows + [last])
        e = arb_mat([[arb(0)] for _ in range(28)] + [[arb(1)]])
        tz = A.solve(e, nonstop=True)
        nrm = sum((tz[c, 0] ** 2 for c in range(29)), arb(0)).sqrt()
        tz = [tz[c, 0] / nrm for c in range(29)]
        return [a2q(tz[c]) for c in range(29)], sc     # scaled unit tangent, scale

    def corrector(self, x0, t0, tz, sc, h, tol=1e-16, maxit=8, acc=None):
        """from z0 + h tz (+ h^2 acc, unscaled), Newton on [F = 0; tz . (z - zp) = 0]; returns (x, t, its, ok, dist/h)"""
        QM = self.QM
        if acc is None:
            xp = [rnd(x0[c] + h * tz[c] * sc[c]) for c in range(28)]
            tp = rnd(t0 + h * tz[28])
        else:
            h2 = h * h
            xp = [rnd(x0[c] + h * tz[c] * sc[c] + h2 * acc[c]) for c in range(28)]
            tp = rnd(t0 + h * tz[28] + h2 * acc[28])
        x, t = list(xp), tp
        arow = [arb(tz[c]) for c in range(29)]
        for it in range(maxit):
            v = QM.vals(x, self.prm(t))
            Fv = QM.evalF(v)
            J = QM.evalJ(v, self.dirv)
            rows = [[arb(J[r][c] * sc[c]) for c in range(29)] for r in range(28)]
            g = sum((tz[c] * (x[c] - xp[c]) / sc[c] for c in range(28)), fmpq(0)) + tz[28] * (t - tp)
            A = arb_mat(rows + [arow])
            b = arb_mat([[arb(-f)] for f in Fv] + [[arb(-g)]])
            dz = A.solve(b, nonstop=True)
            dq = [a2q(dz[c, 0]) for c in range(29)]
            x = [rnd(x[c] + dq[c] * sc[c]) for c in range(28)]
            t = rnd(t + dq[28])
            err = max(abs(float(dz[c, 0].mid())) for c in range(29))
            if not math.isfinite(err) or err > 10 * abs(float(h)) + 1:
                return x, t, it + 1, False, None
            if err < tol:
                dist = math.sqrt(sum(float((x[c] - xp[c]) / sc[c]) ** 2 for c in range(28)) + float(t - tp) ** 2)
                self.lastJ = J
                return x, t, it + 1, True, dist / abs(float(h))
        return x, t, maxit, False, None


def start_points(QM, path):
    d = json.load(open(path))
    names = d['names']
    assert names == QM.names[:33]
    ev = d['ev']
    esub = [{tuple(int(a) for a in k.split(',')): Fraction(c) for k, c in f.items()} for f in d['esub']]
    pts = []
    for sol in d['real']:
        pt = [Fraction(0)] * 33
        for n, (a, b) in zip(ev, sol):
            pt[names.index(n)] = (Fraction(a) + Fraction(b)) / 2
        base = list(pt)
        for n, f in zip(d['elim'], esub):
            tot = Fraction(0)
            for mon, c in f.items():
                term = c
                for i, e in enumerate(mon):
                    if e:
                        term *= base[i] ** e
                tot += term
            pt[names.index(n)] = tot
        pts.append([rnd(F2q(pt[i])) for i in QM.U])
    return pts, (Fraction(d['h']), Fraction(d['g']), Fraction(d['s']))


def record(QM, seg, x, t):
    v = QM.vals(x, seg.prm(t))
    D, dCI, dS, kap = QM.dets(v)
    q, r = QM.qr(v)
    scale = max(abs(xi) for xi in x)
    return dict(t=float(t), sD=sgn(D), sC=sgn(dCI), sS=sgn(dS), lD=alog10(D), lC=alog10(dCI), lS=alog10(dS),
                kap=float(kap.mid()), q=q2f(q), r=q2f(r), lscale=math.log10(max(float(scale), 1.0)) if scale < fmpq(10) ** 300 else 300.0)


def track(QM, seg, x, t, direction, tlo=0, thi=1, maxsteps=400, hmax=0.5, log=None, wall=None):
    """follow the curve from (x, t) with initial direction sign(dt) = direction; returns
    (records, folds, events, status, x, t)"""
    recs = [record(QM, seg, x, t)]
    tz, sc = seg.tangent(x, t, None)
    if (tz[28] > 0) != (direction > 0):
        tz = [-a for a in tz]
    h = 0.002
    folds, events = [], []
    status = 'maxsteps'
    nsteps = 0
    acc = None
    tw0 = time.time()
    while nsteps < maxsteps:
        if wall and time.time() - tw0 > wall:
            status = 'walltime'
            break
        while True:
            hq = F2q(Fraction(h).limit_denominator(10 ** 12))
            x1, t1, its, ok, rel = seg.corrector(x, t, tz, sc, hq, acc=acc)
            if ok and rel > 0.3:
                ok = False
            if ok:
                tz1, sc1 = seg.tangent(x1, t1, [tz[c] * sc[c] for c in range(29)], J=seg.lastJ)
                a = [float(tz[c] * sc[c] / sc1[c]) for c in range(29)]
                na = math.sqrt(sum(y * y for y in a))
                cosang = sum(float(tz1[c]) * a[c] for c in range(29)) / na
                if cosang < 0.95:
                    ok = False
            if ok:
                break
            h *= 0.5
            acc = None if h < 1e-6 else acc
            if h < 1e-14:
                return recs, folds, events, 'stalled', x, t
        nsteps += 1
        if (tz[28] > 0) != (tz1[28] > 0):
            folds.append(float(t1))
        rec = record(QM, seg, x1, t1)
        last = recs[-1]
        if rec['sD'] != last['sD'] or rec['sC'] != last['sC']:
            events.append(dict(k=nsteps, t0=last['t'], t1=rec['t'], sD=(last['sD'], rec['sD']), sC=(last['sC'], rec['sC']),
                               lD=(last['lD'], rec['lD']), lC=(last['lC'], rec['lC'])))
        recs.append(rec)
        # quadratic predictor for the next step: p(u) = X1 + u V1 + u^2 a with p(-hq) = X0 (V1 = sc1 tz1, unscaled)
        V1 = [tz1[c] * sc1[c] for c in range(28)] + [tz1[28]]
        X0 = list(x) + [t]; X1 = list(x1) + [t1]
        acc = [rnd((X0[c] - X1[c] + hq * V1[c]) / (hq * hq)) for c in range(29)]
        x, t, tz, sc = x1, t1, tz1, sc1
        if its <= 4:
            h = min(h * 1.5, hmax)
        elif its >= 6:
            h *= 0.7
        if log:
            kmax = max(range(28), key=lambda c: abs(float(tz[c])))
            log('   step %d t=%.6f h=%.2e its=%d sD=%+d sC=%+d lS=%s kap=%.2e scale=1e%.0f dt/ds=%.2e fastest %s %.2e' % (
                nsteps, float(t), h, its, rec['sD'], rec['sC'], ('%.1f' % rec['lS']) if rec['lS'] is not None else '-', rec['kap'], rec['lscale'],
                float(tz[28]), QM.names[QM.U[kmax]], float(tz[kmax])))
        if t > thi or t < tlo:
            status = 'exit'
            break
        if rec['lscale'] > 250:
            status = 'diverged'
            break
    return recs, folds, events, status, x, t


def end_point(seg, x, t, tend):
    """land exactly on t = tend: Newton at fixed t from the last point (linear extrapolation is not needed: |t - tend| small)"""
    x2, its, err = seg.newton_t(x, F2q(Fraction(tend)))
    return x2, its, err


if __name__ == '__main__':
    args = sys.argv[1:]
    maxsteps = 400
    if '--maxsteps' in args:
        k = args.index('--maxsteps'); maxsteps = int(args[k + 1]); del args[k:k + 2]
    name = args[0]
    base = [Fraction(a) for a in args[1:4]]
    dirv = [Fraction(a) for a in args[4:7]]
    spath = args[7]
    if not os.path.isabs(spath):
        spath = os.path.join(RUNS, spath) if os.path.exists(os.path.join(RUNS, spath)) else spath
    tstart = Fraction(args[8])
    sel = args[9]
    t00 = time.time()
    QM = QModel()
    seg = Segment(QM, base, dirv)
    pts, hgs = start_points(QM, spath)
    assert [Fraction(a) for a in hgs] == [b + tstart * d for b, d in zip(base, dirv)], 'start file is not at t = T_START'
    idx = list(range(len(pts))) if sel == 'all' else [int(a) for a in sel.split(',')]
    print('model loaded (%.0fs); I = %s; J^c = %s; %d start points' % (time.time() - t00, [QM.onames[i] for i in QM.I], QM.Jc, len(pts)), flush=True)
    out = os.path.join(RUNS, 'track_%s.jsonl' % name)
    for k in idx:
        t0 = time.time()
        x, its, err = seg.newton_t(pts[k], F2q(tstart))
        st = record(QM, seg, x, F2q(tstart))
        direction = 1 if tstart == 0 else -1
        recs, folds, events, status, xe, te = track(QM, seg, x, F2q(tstart), direction, maxsteps=maxsteps)
        endinfo = None
        if status == 'exit':
            tend = 1 if te > 1 else 0
            xe2, its2, err2 = end_point(seg, xe, te, tend)
            er = record(QM, seg, xe2, F2q(Fraction(tend)))
            endinfo = dict(tend=tend, newton_its=its2, err=err2, rec=er, x=[str(a) for a in xe2[:5]])
        res = dict(seg=name, base=[str(a) for a in base], dir=[str(a) for a in dirv], start=k, tstart=str(tstart), polish=(its, err),
                   status=status, nsteps=len(recs) - 1, folds=folds, events=events, end=endinfo,
                   sD=sorted(set(r['sD'] for r in recs)), sC=sorted(set(r['sC'] for r in recs)), sS=sorted(set(r['sS'] for r in recs)),
                   minkap=min(r['kap'] for r in recs), maxscale=max(r['lscale'] for r in recs),
                   tmin=min(r['t'] for r in recs), tmax=max(r['t'] for r in recs), recs=recs, seconds=round(time.time() - t0))
        with open(out, 'a') as fh:
            fh.write(json.dumps(res) + '\n')
        print('branch %d: %s, %d steps, t in [%.3f, %.3f], folds %s, sign D %s, sign dCI %s, sign detS %s, events %d, min kappa %.2e, max scale 1e%.0f, end %s (%.0fs)'
              % (k, status, len(recs) - 1, res['tmin'], res['tmax'], ['%.4f' % f for f in folds], res['sD'], res['sC'], res['sS'],
                 len(events), res['minkap'], res['maxscale'], (endinfo['tend'], endinfo['rec']['sS'], round(endinfo['rec']['q'], 3)) if endinfo else None,
                 time.time() - t0), flush=True)
