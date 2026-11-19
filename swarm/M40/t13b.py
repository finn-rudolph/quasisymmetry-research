import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from m40_real import Real
R = Real(with10=False)
hgs, ev, pts = R.load('invQ_1_6_1')
pts = sorted(pts, key=lambda pt: max(abs(pt[n]) for n in ev))
for k in (0, 1, 4):
    e, res = R.complete(hgs, ev, pts[k])
    X, c = R.F.jet(*hgs, e)
    Je, Mo, Jx = R.F.linearise(X, R.F.dir_hgs())
    Ms, rs, cs = R.equilibrate(Mo)
    svC = np.linalg.svd(Ms[:, :30], compute_uv=False)
    svM = np.linalg.svd(Ms, compute_uv=False)
    print('point %d: rel res %.1e; singular values of C (last 5): %s; of M (last 5): %s' % (k, res, np.array2string(svC[-5:], precision=2), np.array2string(svM[-5:], precision=2)))
    # dependence on the free coordinates
    e2 = e.copy()
    for n in R.free:
        e2[R.F.eidx[n]] = 1.0
    e2, res2, it = R.F.newton(*hgs, e2, fixed=set(R.free))
    X2, c2 = R.F.jet(*hgs, e2)
    _, Mo2, _ = R.F.linearise(X2, R.F.dir_hgs())
    Ms2, _, _ = R.equilibrate(Mo2)
    print('    with free coordinates = 1 (rel res %.1e): singular values of C (last 5): %s' % (res2, np.array2string(np.linalg.svd(Ms2[:, :30], compute_uv=False)[-5:], precision=2)))
