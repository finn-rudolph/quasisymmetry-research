"""M56 t4: Newton convergence in the corrector (err sequence) and a finite-difference check of the t-column."""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction
from m56_track import *
QM = QModel()
seg = Segment(QM, [1, 6, 1], [0, 0, Fraction(-2, 5)])
pts, hgs = start_points(QM, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'M40', 'runs', 'invQ_1_6_1.json'))
x, its, err = seg.newton_t(pts[5], fmpq(0))
print('newton_t', its, err)
t = fmpq(0)
v = QM.vals(x, seg.prm(t)); J = QM.evalJ(v, seg.dirv); F0 = QM.evalF(v)
eps = fmpq(1, 10 ** 30)
v2 = QM.vals(x, seg.prm(t + eps)); F1 = QM.evalF(v2)
fd = [float((a - b) / eps) for a, b in zip(F1, F0)]
print('t-column vs finite difference, max rel dev:', max(abs(fd[r] - float(J[r][28])) / (abs(float(J[r][28])) + 1e-300) for r in range(28)))
k = 3
xp = list(x); xp[k] = x[k] * (1 + eps)
F2 = QM.evalF(QM.vals(xp, seg.prm(t)))
fd2 = [float((a - b) / (x[k] * eps)) for a, b in zip(F2, F0)]
print('column %d vs fd, max rel dev:' % k, max(abs(fd2[r] - float(J[r][k])) / (abs(float(J[r][k])) + 1e-300) for r in range(28)))
tz, sc = seg.tangent(x, t, None)
# instrumented corrector
for h in [Fraction(1, 1000), Fraction(1, 100)]:
    hq = F2q(h)
    xp = [rnd(x[c] + hq * tz[c] * sc[c]) for c in range(28)]; tp = rnd(t + hq * tz[28])
    xx, tt = list(xp), tp
    arow = [arb(tz[c]) for c in range(29)]
    for it in range(8):
        v = QM.vals(xx, seg.prm(tt)); Fv = QM.evalF(v); J = QM.evalJ(v, seg.dirv)
        rows = [[arb(J[r][c] * sc[c]) for c in range(29)] for r in range(28)]
        g = sum((tz[c] * (xx[c] - xp[c]) / sc[c] for c in range(28)), fmpq(0)) + tz[28] * (tt - tp)
        A = arb_mat(rows + [arow]); b = arb_mat([[arb(-f)] for f in Fv] + [[arb(-g)]])
        dz = A.solve(b, nonstop=True)
        dq = [a2q(dz[c, 0]) for c in range(29)]
        xx = [rnd(xx[c] + dq[c] * sc[c]) for c in range(28)]; tt = rnd(tt + dq[28])
        rad = max(float(dz[c, 0].rad()) for c in range(29))
        print('h=%s it %d: max|dz| %.2e, max radius %.2e, max|F|/scale %.2e' % (h, it, max(abs(float(dz[c, 0].mid())) for c in range(29)), rad,
              max(abs(float(f)) for f in Fv)), flush=True)
