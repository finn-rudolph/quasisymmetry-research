"""M94: orders in g of all 28 even stage-9 coordinates (M40's model, M56's Q-model, free coordinates 0) along
E_T(R) half-arcs that end at g = 0.  Re-tracks a half-arc with M81's tracker (as swarm/M94/prior/gedge_jet.py), lifts
and polishes points in M65's raw 56 x 56 system (Model56), and fits, per coordinate, the slope of log|y_i| against
log|g| on the points with GMIN < |g| < GMAX and Newton residual < 1e-9.  Also prints q, Lq = q + 4hs - h^2 + hg and
v(y).  Numerical (float64).  usage: jetorders.py INDEX:DIRECTION:STEPS [...]
"""
import os, sys, json, time, math
os.environ['M81_STOPDELL'] = '0'
os.environ['M81_ROWEVERY'] = '1000000'
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M81'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M79', 'review'))
import arcs
from ref_et56 import Model56

TMP = os.path.join(ROOT, 'swarm', 'M79', 'scratch', 'tmp')
GMIN = float(os.environ.get('GMIN', '3e-6')); GMAX = float(os.environ.get('GMAX', '3e-3'))


def main():
    arcs.init(os.path.join(ROOT, 'swarm', 'M81', 'starts.json'))
    M = Model56(evencore=os.path.join(TMP, 'evencore_q.pkl'))
    U = [M.names[i] for i in M.U]
    st_all = {r['index']: r for r in json.load(open(os.path.join(ROOT, 'swarm', 'M81', 'starts.json')))}
    for arg in sys.argv[1:]:
        idx, dn, K = arg.split(':'); idx = int(idx); K = int(K)
        st = st_all[idx]
        X0 = np.array([float(v) for v in st['X']])
        Y0, res, nd = arcs.TR.polish(np.concatenate([X0, [1.0]]).astype(complex), arcs.plane(11, 1.0))
        col = []
        out = arcs.track(Y0.real, 1 if dn == 'plus' else -1, K + 50, [float(v) for v in st['x25']], collect=col)
        print('# arc %d %s: re-tracked %d points, end %s' % (idx, dn, len(col), out.get('end')))
        pts = []
        for step, Y in col:
            g = float(Y[9])
            if not (GMIN < abs(g) < GMAX):
                continue
            h = float(Y[11]); X = Y[:11].astype(complex); s = X[10]
            try:
                y = M.lift(X, h)
                I, d25, d26 = M.choose_I(y, h, g, s)
                w = M.init_w(y, h, g, s, I)
                z = np.concatenate([y, w, [g, s]])
                z, res, last, cond = M.newton64(z, h, I, its=12)
            except Exception as ex:
                continue
            if res > 1e-9:
                continue
            yN = z[:28].real
            q = 2 * M.ev_q(M.xfull(z[:28], h, z[54], z[55])).real
            pts.append((z[54].real, h, z[55].real, q, yN))
        if len(pts) < 4:
            print('#  too few points', len(pts)); continue
        gs = np.array([abs(p[0]) for p in pts]); lg = np.log10(gs)
        print('#  %d points, |g| from %.2e to %.2e; limit (h, s) ~ (%.6f, %.6f)' % (len(pts), gs.max(), gs.min(), pts[-1][1], pts[-1][2]))
        A = np.vstack([lg, np.ones_like(lg)]).T
        line = []
        for i, n in enumerate(U):
            v = np.array([abs(p[4][i]) for p in pts]) + 1e-300
            sl = np.linalg.lstsq(A, np.log10(v), rcond=None)[0][0]
            line.append('%s:%+.2f(%.1e)' % (n, sl, v[-1]))
        for k in range(0, len(line), 7):
            print('   ' + '  '.join(line[k:k + 7]))
        for name, f in (('q', lambda p: p[3]), ('q+4hs', lambda p: p[3] + 4 * p[1] * p[2]),
                        ('Lq', lambda p: p[3] + 4 * p[1] * p[2] - p[1] ** 2 + p[1] * p[0]),
                        ('v2', lambda p: -p[3] + (p[0] - 4 * p[1]) * p[2]),
                        ('vell', lambda p: p[0] - 4 * p[1] + 4 * p[2])):
            v = np.array([abs(f(p)) for p in pts]) + 1e-300
            sl = np.linalg.lstsq(A, np.log10(v), rcond=None)[0][0]
            print('   %-6s slope %+.2f, last value %+.4e' % (name, sl, f(pts[-1])))
        sys.stdout.flush()


if __name__ == '__main__':
    main()
