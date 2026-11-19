"""M56 t8: at the certified non-rigid real jet y* (m56_cert2), is v(y*) in Pi(y*)?  Interval enclosure over the
certified box X x T (which contains y* = x(t*)): S (2 x 2 Schur complement), the kernel direction k = (S01, -S00) of
the singular S(y*), v = (q + 4hs, -q + (g - 4h)s), and det[v, k] / (|v| |k|) = sin(angle(v, Pi)).  If the enclosure of
det[v, k] excludes 0 (and (S00, S01) != 0), then v(y*) is NOT in Pi(y*): (R_A) holds at y*, so y* does not extend
to stage 10 (M40 Theorem 2).  usage: t8_vPi.py CERT_JSON  (PREC 2000)"""
import sys, os, json, time
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import flint
flint.ctx.prec = 2000
from flint import fmpq, arb, arb_mat
import m56_track as T
T.PREC = 2000
flint.ctx.prec = 2000
import m56_cert as C
t00 = time.time()
d = json.load(open(sys.argv[1])); d2 = json.load(open(sys.argv[1].replace('.json', '_cert2.json')))
base = [Fraction(v) for v in d['base']]; dirv = [Fraction(v) for v in d['dir']]
QM = T.QModel(); seg = T.Segment(QM, base, dirv)
t1, t2 = T.F2q(Fraction(d2['t1'])), T.F2q(Fraction(d2['t2']))
tmid = T.rnd((t1 + t2) / 2)
x, its, err = seg.newton_t([T.rnd(T.F2q(Fraction(v))) for v in d['x_mid']], tmid, tol=1e-300, maxit=30)
AE = C.ArbEval(QM)
sc = QM.scales(x)
Tint = arb(tmid) + arb(0, (t2 - t1) / 2 * fmpq(11, 10))
ok, XT, KT, w = C.krawczyk(QM, AE, seg, x, Tint, fmpq(1, 10 ** 140), sc)
print('Krawczyk on X x T: %s' % ok, flush=True)
prm = [arb(b) + Tint * arb(dd) for b, dd in zip(seg.base, seg.dirv)]
v = C.vals_arb(QM, XT, prm)
pw = AE.powers(v)
M = AE.M_at(pw)
CJI = arb_mat([[M[r][c] for c in QM.I] for r in QM.J])
X_ = CJI.solve(arb_mat([[M[r][c] for c in (30, 31)] for r in QM.J]))
S = [[M[r][c] - sum((M[r][QM.I[k]] * X_[k, j] for k in range(26)), arb(0)) for j, c in enumerate((30, 31))] for r in QM.Jc]
detS = S[0][0] * S[1][1] - S[0][1] * S[1][0]
q = 2 * AE.ev(C.ArbEval.__dict__ and [(arb(c), [(i, e) for i, e in enumerate(m) if e]) for m, c in zip(QM.qpoly.monoms(), QM.qpoly.coeffs())], pw)
r = 2 * AE.ev([(arb(c), [(i, e) for i, e in enumerate(m) if e]) for m, c in zip(QM.rpoly.monoms(), QM.rpoly.coeffs())], pw) / 2
q = q / 2
h, g, s = prm
vv = (q + 4 * h * s, -q + (g - 4 * h) * s)
k1 = (S[0][1], -S[0][0]); k2 = (S[1][1], -S[1][0])
for name, kk in (('row 0', k1), ('row 1', k2)):
    dvk = vv[0] * kk[1] - vv[1] * kk[0]
    nrm = (vv[0] ** 2 + vv[1] ** 2).sqrt() * (kk[0] ** 2 + kk[1] ** 2).sqrt()
    print('kernel from %s: k = (%s, %s); det[v, k] = %s; sin(angle(v, Pi)) = %s' % (name, kk[0].str(6, radius=True), kk[1].str(6, radius=True),
          dvk.str(6, radius=True), (dvk / nrm).str(6, radius=True)), flush=True)
print('on X x T: det S = %s (contains 0: %s); S = [[%s, %s], [%s, %s]]' % (detS.str(4, radius=True), detS.contains(0), S[0][0].str(5), S[0][1].str(5), S[1][0].str(5), S[1][1].str(5)))
print('q = %s, r = %s, v = (%s, %s)' % (q.str(10, radius=True), r.str(10, radius=True), vv[0].str(10, radius=True), vv[1].str(10, radius=True)))
print('s* in %s (%.0fs)' % (s.str(20, radius=True), time.time() - t00), flush=True)
