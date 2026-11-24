"""Referee of M81: the 'g^2 law' on CORE10's stage-9 cover, off E_T.  Real fibre points of core[0..4] at a rational
point (1, g0, s0) (msolve's boxes, a .ms.out file of ref81_check.py) are continued in arb (ref81_core.track_ball,
256 bits) at fixed h = 1, s = s0 along g -> 0 (g = g0 * 10^-k/2, k = 1, 2, ...); at each point the five informative
rows relative to their term scale (log10 |row| / f_abs, as M81) and N = their max.  Numerical.
usage: ref81_gscan.py MS.out g0 s0 [NPTS]"""
import sys, os, math
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ref81_core as RC
import flint
from flint import arb, fmpq

raw = RC.RF.load_core()
B = RC.Ball(raw)
boxes = RC.RF.parse_boxes(open(sys.argv[1]).read())
g0, s0 = Fraction(sys.argv[2]), Fraction(sys.argv[3])
npts = int(sys.argv[4]) if len(sys.argv) > 4 else 8
q = lambda F: fmpq(F.numerator, F.denominator)
mids = [[(lo + hi) / 2 for lo, hi in bx] for bx in boxes]
mids.sort(key=lambda m: max(abs(float(v)) for v in m))          # moderate coordinates first
print('# %s: %d real fibre points at (1, %s, %s); the %d with the smallest coordinates continued along g -> 0, s fixed'
      % (os.path.basename(sys.argv[1]), len(boxes), g0, s0, npts))
gs = [g0 * Fraction(1, 10) ** k / (2 if j else 1) for k in range(0, 7) for j in (0, 1)][1:]
for m in mids[:npts]:
    x = [arb(q(v)) for v in m]
    pprev = [fmpq(1), q(g0), q(s0)]
    line = []
    for g in gs:
        p1 = [fmpq(1), q(g), q(s0)]
        x1 = RC.track_ball(B, [v.mid() for v in x], pprev, p1)
        if x1 is None:
            line.append('g %.1e: path lost' % float(g))
            break
        flint.ctx.prec = 256
        par = [arb(1), arb(q(g)), arb(q(s0))]
        v = list(x1) + par
        va = [abs(t) for t in v]
        rel = []
        for j in RC.INFO:
            val, _ = B.FP[j].eval(v, deriv=False)
            sc, _ = B.FA[j].eval(va, deriv=False)
            rel.append(math.log10(abs(float(val.mid())) / float(sc.mid())))
        line.append('g %.1e: N %.2f rows %s' % (float(g), max(rel), ' '.join('%.1f' % r for r in rel)))
        x, pprev = x1, p1
    print('start max|x| %.1e' % max(abs(float(t)) for t in m))
    for l_ in line:
        print('   ' + l_)
