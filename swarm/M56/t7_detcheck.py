"""M56 t7: why does arb_mat.det report a relative radius 5e-6 for D at exact entries?  Compare with the EXACT
determinant (fmpq_mat) at the rational point of start 22 of (1,6,1)."""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import flint
from fractions import Fraction
from m56_track import *
from flint import fmpq_mat
QM = QModel()
seg = Segment(QM, [1, 6, 1], [0, 0, Fraction(-2, 5)])
pts, hgs = start_points(QM, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'M40', 'runs', 'invQ_1_6_1.json'))
x, its, err = seg.newton_t(pts[22], fmpq(0))
v = QM.vals(x, seg.prm(fmpq(0)))
M = QM.evalM(v)
cols = QM.I + [30, 31]; rows = QM.J + QM.Jc
t0 = time.time()
Dq = fmpq_mat([[M[r][c] for c in cols] for r in rows]).det()
t1 = time.time()
for prec in (400, 2000):
    flint.ctx.prec = prec
    Da = arb_mat([[arb(M[r][c]) for c in cols] for r in rows]).det()
    print('prec %d: arb det %s' % (prec, Da.str(8, radius=True)))
    print('   entry radii: max %.1e' % max(float(arb(M[r][c]).rad()) for r in rows for c in cols))
print('exact det: sign %d, log10 %.3f (%.1fs); inside the arb ball: %s' % ((Dq > 0) - (Dq < 0), alog10(arb(Dq)), t1 - t0, Da.contains(arb(Dq))))
