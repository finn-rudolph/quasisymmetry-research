"""M81: are the float64 arc rows limited by the tracker's tolerance?  Re-track an arc to a recorded point (as
refine.py), then (a) rows at the tracked point as arcs.py computes them (CORE10 continued from the start), (b) rows
after polishing the E_T point in float64 at fixed h (Newton to the noise floor) and CORE10 Newton to 1e-15.
usage: polish_check.py STARTS.json INDEX DIRECTION STEP H G S"""
import sys, os, json, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import arcs
sp, idx, dn, K = sys.argv[1], int(sys.argv[2]), sys.argv[3], int(sys.argv[4])
tgt = np.array([float(v) for v in sys.argv[5:8]])
arcs.init(sp)
st = {r['index']: r for r in json.load(open(sp))}[idx]
X0 = np.array([float(v) for v in st['X']])
Y0, res, nd = arcs.TR.polish(np.concatenate([X0, [1.0]]).astype(complex), arcs.plane(11, 1.0))
col = []
arcs.track(Y0.real, 1 if dn == 'plus' else -1, K + 300, [float(v) for v in st['x25']], collect=col)
dist = [np.max(np.abs(Yk[[11, 9, 10]] - tgt) / np.maximum(np.abs(tgt), 1.0)) for _, Yk in col]
Y = col[int(np.argmin(dist))][1]
r0 = arcs.PS.residual(Y.astype(complex), arcs.plane(11, Y[11]))
Yp, res, nd = arcs.TR.polish(Y.astype(complex), arcs.plane(11, Y[11]))
Yp = Yp.real
for lab, YY, rr in (('tracked', Y, r0), ('polished', Yp, res)):
    e31, e33, g, s, h = YY[0], YY[2], YY[9], YY[10], YY[11]
    cands = arcs.CX.start(h, g, s, -e33 - 2 * h * s, -e31)
    x, cres = arcs.CF.core_newton(np.array(cands[0][1]), (h, g, s), its=10, tol=1e-16)
    rows = arcs.CF.rowvals(x, (h, g, s))
    print('%-8s E_T residual %.1e, |dY| to polished %.1e; CORE10 residual %.1e; log10 rho %s' % (
        lab, rr, arcs.wn(YY - Yp, Yp), cres, ' '.join('%.2f' % math.log10(max(abs(v) / fa, 1e-300)) for v, fa in rows)))
