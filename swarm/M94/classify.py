"""M94: classify the half-arcs of E_T(R) that end at g = 0 (the 70 of swarm/M94/prior/gedge_classify_cl.txt) by
  (1) the orders in g of the three SB coordinates e5_1, e6_2, e7_1 (slopes of log|y_i| against log|g|), and
  (2) the (AX0) test of ax0test.py: Newton on the 28 even conditions at g = 0 (e7_1 := 0, s free, h fixed) from the
      lifted points; D = max |y_lo(AX0 zero) - y_lo(arc point)| at the two smallest |g| used.  An end at an (AX0)
      stage-9 jet has D proportional to |g| (D/|g| stable); otherwise no zero nearby (D of order 1 or Newton fails).
Numerical (float64).  usage: classify.py LIST.txt [GMIN GMAX] > out.txt
"""
import os, sys, json, math
os.environ['M81_STOPDELL'] = '0'
os.environ['M81_ROWEVERY'] = '1000000'
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M81'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M79', 'review'))
import arcs
from ref_et56 import Model56
from ax0test import newton_ax0

TMP = os.path.join(ROOT, 'swarm', 'M79', 'scratch', 'tmp')
GMIN = float(sys.argv[2]) if len(sys.argv) > 2 else 2e-6
GMAX = float(sys.argv[3]) if len(sys.argv) > 3 else 2e-3


def main():
    arcs.init(os.path.join(ROOT, 'swarm', 'M81', 'starts.json'))
    M = Model56(evencore=os.path.join(TMP, 'evencore_q.pkl'))
    U = [M.names[i] for i in M.U]
    i71 = U.index('e7_1'); i83 = U.index('e8_3'); i62 = U.index('e6_2'); i51 = U.index('e5_1')
    lo = [i for i, n in enumerate(U) if int(n[1]) <= 5]
    st_all = {r['index']: r for r in json.load(open(os.path.join(ROOT, 'swarm', 'M81', 'starts.json')))}
    todo = []
    for line in open(sys.argv[1]):
        if line.startswith('#') or not line.strip():
            continue
        f = line.split()
        todo.append((int(f[0]), f[1], int(f[2])))
    print('# classify.py: %d half-arcs; points with %.0e < |g| < %.0e' % (len(todo), GMIN, GMAX))
    print('# arc dir | n pts, |g| range | (h*, s*) | slopes e5_1 e6_2 e7_1 | g*e6_2, g^2*e7_1, g*e7_1 at the last point | '
          '(AX0) Newton at the two smallest |g|: res, D, D/|g| | class')
    for idx, dn, K in todo:
        st = st_all[idx]
        X0 = np.array([float(v) for v in st['X']])
        try:
            Y0, res, nd = arcs.TR.polish(np.concatenate([X0, [1.0]]).astype(complex), arcs.plane(11, 1.0))
            col = []
            arcs.track(Y0.real, 1 if dn == 'plus' else -1, K + 50, [float(v) for v in st['x25']], collect=col)
        except Exception as ex:
            print('%6d %-5s | track failed: %s' % (idx, dn, ex)); continue
        # the final approach to g = 0: the last stretch on which |g| decreases monotonically to its minimum
        gs = np.array([abs(Y[9]) for _, Y in col])
        kmin = int(np.argmin(gs))
        pts = []
        k = kmin
        while k >= 0 and gs[k] < GMAX:
            if gs[k] > GMIN:
                pts.append(k)
            k -= 1
        pts = pts[::-1]
        if len(pts) > 14:
            pts = [pts[int(round(i))] for i in np.linspace(0, len(pts) - 1, 14)]
        rec = []
        for k in pts:
            step, Y = col[k]
            h = float(Y[11]); X = Y[:11].astype(complex); g, s = X[9], X[10]
            try:
                y = M.lift(X, h)
                I, d25, d26 = M.choose_I(y, h, g, s)
                w = M.init_w(y, h, g, s, I)
                z = np.concatenate([y, w, [g, s]])
                z, res, last, cond = M.newton64(z, h, I, its=12)
            except Exception:
                continue
            if not np.isfinite(res) or res > 1e-9:
                continue
            rec.append((z[54].real, h, z[55].real, z[:28].real.copy()))
        if len(rec) < 3:
            print('%6d %-5s | too few polished points (%d)' % (idx, dn, len(rec))); continue
        lg = np.log10(np.array([abs(r[0]) for r in rec]))
        A = np.vstack([lg, np.ones_like(lg)]).T
        sl = [np.linalg.lstsq(A, np.log10(np.array([abs(r[3][i]) for r in rec]) + 1e-300), rcond=None)[0][0] for i in (i51, i62, i71)]
        g, h, s, y = rec[-1]
        ax = []
        for (g_, h_, s_, y_) in rec[-2:]:
            y0 = y_.astype(complex); y0[i71] = 0; y0[i83] = 0
            y1, s1, r1, its, first = newton_ax0(M, y0, h_, complex(s_), i71)
            D = float(np.max(np.abs(y1[lo] - y_[lo]))) if np.isfinite(r1) else float('inf')
            ax.append((r1, D, D / abs(g_), abs(g_)))
        ok = all(a[0] < 1e-11 for a in ax) and ax[-1][1] < 0.05 and ax[-1][1] < ax[0][1] * 1.05 and \
            0.5 < (ax[-1][2] / ax[0][2] if ax[0][2] > 0 else 0) < 2.0
        p2 = sl[1] < -0.6
        cls = ('AX0' if ok else 'not-AX0') + (', e6_2 escapes' if p2 else ', e6_2 bounded') + \
              (', e5_1 escapes' if sl[0] < -0.5 else '')
        print('%6d %-5s | %2d, %.1e..%.1e | (%.5f, %+.5f) | %+.2f %+.2f %+.2f | %+.3e %+.3e %+.3e | %.0e %.2e %.2e ; %.0e %.2e %.2e | %s'
              % (idx, dn, len(rec), abs(rec[0][0]), abs(rec[-1][0]), h, s, sl[0], sl[1], sl[2], g * y[i62], g * g * y[i71],
                 g * y[i71], ax[0][0], ax[0][1], ax[0][2], ax[-1][0], ax[-1][1], ax[-1][2], cls), flush=True)


if __name__ == '__main__':
    main()
