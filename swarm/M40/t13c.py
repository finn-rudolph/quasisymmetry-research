import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from m40_real import Real
R = Real(with10=False)
F = R.F
hgs, ev, pts = R.load('invQ_1_6_1')
pts = sorted(pts, key=lambda pt: max(abs(pt[n]) for n in ev))
rng = np.random.default_rng(0)
for k in (0, 4):
    e, res = R.complete(hgs, ev, pts[k])
    X, c = F.jet(*hgs, e)
    print('point %d: max |jet coefficient| by level:' % k, ['%.1e' % np.abs(X[F.lev == L]).max() for L in range(2, 9)])
    print('   kernel coordinates by level:', {L: '%.1e' % max(abs(e[F.eidx[n]]) for n in F.enames if n.startswith('e%d_' % L)) for L in range(3, 9)})
    for trial in range(3):
        e2 = e * (1 + (1e-13 if trial else 0) * rng.standard_normal(len(e)))
        X2, c2 = F.jet(*hgs, e2)
        Je, Mo, _ = F.linearise(X2)
        Ms, rs, cs = R.equilibrate(Mo)
        svC = np.linalg.svd(Ms[:, :30], compute_uv=False)
        svM = np.linalg.svd(Ms, compute_uv=False)
        print('   perturbation %d: sv C last 4: %s | sv M last 4: %s' % (trial, ' '.join('%.3e' % x for x in svC[-4:]), ' '.join('%.3e' % x for x in svM[-4:])))
