"""M94: classify the half-arcs of E_T(R) that end at g = 0 by the (AX0) stage-9 defect of the low jet.

The 28 even conditions of M40's stage-9 model are affine in the levels >= 6:  F = F_0(y_lo; h, g, s) + A(y_lo; h, g, s) y_hi.
For an arc point (y, h, g, s) put
    delta := min over y_hi of || (F_0(y_lo; h, 0, s) + A(y_lo; h, 0, s) y_hi) / scale ||_2
(scale: the sum of |terms| of F_0 per row; least squares in the 14 non-free coordinates of levels 6-8).
delta = 0 iff y_lo is the low part of an (AX0) stage-9 jet over (h, 0, s) (bounded invariant stage-9 jet at g = 0).
Along a half-arc: slope of log delta against log |g| about 1 = the end is an (AX0) stage-9 jet; about 0 = it is not.
Also: slopes of |e5_1|, |e6_2|, |e7_1|, and the last values of g e6_2 and g^2 e7_1.
Numerical (float64).  usage: classify2.py LIST.txt [GMIN GMAX] > out.txt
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
from ax0test import evF

TMP = os.path.join(ROOT, 'swarm', 'M79', 'scratch', 'tmp')
GMIN = float(sys.argv[2]) if len(sys.argv) > 2 else 2e-6
GMAX = float(sys.argv[3]) if len(sys.argv) > 3 else 2e-3


def defect(M, y, h, s, hi):
    y0 = y.astype(complex).copy(); y0[hi] = 0
    F0, dF, sc = evF(M, y0, h, 0.0, s)
    A = dF[:, [M.U[i] for i in hi]]
    As = A / sc[:, None]; b = -F0 / sc
    cs = np.maximum(np.abs(As).max(axis=0), 1e-300)
    sol, *_ = np.linalg.lstsq(As / cs[None, :], b, rcond=1e-13)
    r = As @ (sol / cs) - b
    sv = np.linalg.svd(As / cs[None, :], compute_uv=False)
    return float(np.linalg.norm(r)), float(sv[-1] / sv[0]), float(sv[-2] / sv[0])


def lsq(x, yv):
    A = np.vstack([x, np.ones_like(x)]).T
    return float(np.linalg.lstsq(A, np.asarray(yv), rcond=None)[0][0])


def main():
    arcs.init(os.path.join(ROOT, 'swarm', 'M81', 'starts.json'))
    M = Model56(evencore=os.path.join(TMP, 'evencore_q.pkl'))
    U = [M.names[i] for i in M.U]
    i71 = U.index('e7_1'); i62 = U.index('e6_2'); i51 = U.index('e5_1')
    hi = [i for i, n in enumerate(U) if int(n[1]) >= 6]
    lo4 = [i for i, n in enumerate(U) if int(n[1]) <= 4]
    lo5 = [i for i, n in enumerate(U) if int(n[1]) == 5 and n != 'e5_1']
    st_all = {r['index']: r for r in json.load(open(os.path.join(ROOT, 'swarm', 'M81', 'starts.json')))}
    todo = []
    for line in open(sys.argv[1]):
        if line.startswith('#') or not line.strip():
            continue
        f = line.split()
        todo.append((int(f[0]), f[1], int(f[2])))
    print('# classify2.py: %d half-arcs; points with %.0e < |g| < %.0e on the final approach to g = 0' % (len(todo), GMIN, GMAX))
    print('# arc dir | n, |g| range | (h, s) at the last point | max |levels 3-4|, max |level 5 without e5_1| | slopes e5_1 e6_2 e7_1 | '
          'g e6_2, g^2 e7_1 (last) | delta: first, last, slope | sigma_min/sigma_max of A(g=0), next | class')
    for idx, dn, K in todo:
        st = st_all[idx]
        X0 = np.array([float(v) for v in st['X']])
        try:
            Y0, res, nd = arcs.TR.polish(np.concatenate([X0, [1.0]]).astype(complex), arcs.plane(11, 1.0))
            col = []
            arcs.track(Y0.real, 1 if dn == 'plus' else -1, K + 50, [float(v) for v in st['x25']], collect=col)
        except Exception as ex:
            print('%6d %-5s | track failed: %s' % (idx, dn, ex)); continue
        gs = np.array([abs(Y[9]) for _, Y in col])
        kmin = int(np.argmin(gs))
        pts = []
        k = kmin
        while k >= 0 and gs[k] < GMAX:
            if gs[k] > GMIN:
                pts.append(k)
            k -= 1
        pts = pts[::-1]
        if len(pts) > 16:
            pts = [pts[int(round(i))] for i in np.linspace(0, len(pts) - 1, 16)]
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
            yy = z[:28].real.copy()
            d, s1, s2 = defect(M, yy, h, z[55].real, hi)
            rec.append((z[54].real, h, z[55].real, yy, d, s1, s2))
        if len(rec) < 3:
            print('%6d %-5s | too few polished points (%d of %d)' % (idx, dn, len(rec), len(pts)), flush=True); continue
        lg = np.log10(np.array([abs(r[0]) for r in rec]))
        sl = [lsq(lg, np.log10(np.array([abs(r[3][i]) for r in rec]) + 1e-300)) for i in (i51, i62, i71)]
        sd = lsq(lg, np.log10(np.array([r[4] for r in rec]) + 1e-300))
        g, h, s, y, d, s1, s2 = rec[-1]
        if sl[0] < -0.5:
            cls = '3 or unbounded low jet (e5_1 escapes)'
        elif sd > 0.7 and sl[1] > -0.4:
            cls = '1 (AX0 end)'
        elif sd < 0.3 and sl[1] < -0.7:
            cls = '2'
        else:
            cls = 'unresolved'
        print('%6d %-5s | %2d, %.1e..%.1e | (%.5f, %+.5f) | %.1e %.1e | %+.2f %+.2f %+.2f | %+.3e %+.3e | %.2e %.2e %+.2f | %.1e %.1e | %s'
              % (idx, dn, len(rec), abs(rec[0][0]), abs(rec[-1][0]), h, s, np.max(np.abs(y[lo4])), np.max(np.abs(y[lo5])),
                 sl[0], sl[1], sl[2], g * y[i62], g * g * y[i71], rec[0][4], d, sd, s1, s2, cls), flush=True)


if __name__ == '__main__':
    main()
