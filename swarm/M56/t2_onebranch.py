"""M56 t2: one branch with a step log (timing and behaviour)."""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction
from m56_track import *
QM = QModel()
seg = Segment(QM, [1, 6, 1], [0, 0, Fraction(-2, 5)])
pts, hgs = start_points(QM, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'M40', 'runs', 'invQ_1_6_1.json'))
k = int(sys.argv[1]); ms = int(sys.argv[2])
t0 = time.time()
x, its, err = seg.newton_t(pts[k], fmpq(0))
recs, folds, events, status, xe, te = track(QM, seg, x, fmpq(0), 1, maxsteps=ms, log=lambda s_: print(s_, flush=True))
print(status, folds, events, '%.1fs' % (time.time() - t0))
