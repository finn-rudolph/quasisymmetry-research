"""M56 t1: speed and sanity of the tracker pieces at the start points of (1,6,1)."""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction
from m56_track import *
t0 = time.time()
QM = QModel()
print('load %.1fs; dU entries %d terms %d; odd terms %d; I=%s J^c=%s' % (time.time() - t0, sum(len(r) for r in QM.dU),
      sum(len(g) for r in QM.dU for c, g in r), sum(len(f) for row in QM.odd for c, f in row), [QM.onames[i] for i in QM.I], QM.Jc), flush=True)
seg = Segment(QM, [1, 6, 1], [0, 0, Fraction(-2, 5)])
pts, hgs = start_points(QM, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'M40', 'runs', 'invQ_1_6_1.json'))
x = pts[int(sys.argv[1]) if len(sys.argv) > 1 else 0]
v = QM.vals(x, seg.prm(fmpq(0)))
t0 = time.time(); Fv = QM.evalF(v); t1 = time.time(); J = QM.evalJ(v, seg.dirv); t2 = time.time(); D = QM.dets(v); t3 = time.time()
print('evalF %.3fs evalJ %.3fs dets %.3fs; max|F| at start %.2e' % (t1 - t0, t2 - t1, t3 - t2, max(abs(float(f)) for f in Fv)), flush=True)
for k in range(len(pts)):
    t0 = time.time()
    x, its, err = seg.newton_t(pts[k], fmpq(0))
    r = record(QM, seg, x, fmpq(0))
    print('start %d: newton its %d err %.1e; %s (%.1fs)' % (k, its, err, {a: (round(b, 3) if isinstance(b, float) else b) for a, b in r.items()}, time.time() - t0), flush=True)
    if k >= int(sys.argv[2] if len(sys.argv) > 2 else 3):
        break
