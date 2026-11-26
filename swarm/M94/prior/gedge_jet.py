"""M94 prior-art check, first test (c): does the full stage-9 jet stay bounded along E_T(R) arcs that end at g = 0?

For each given half-arc of M81/ARCS (start index, direction), re-track M70's kernel form with M81's tracker
(arcs.track, M81_STOPDELL=0 as on the cluster, no rows) to its end; at the points nearest to |g| = 10^-1, 10^-1.5, ...
lift the point to the 28 even coordinates (M70's back-substitution) and polish it as a zero of M65's raw 56 x 56
system 'ET' at fixed h (Model56 of swarm/M79/review/ref_et56.py, as M92's ea_jetsize.py). Prints h, g, s, |v|, |X|,
the largest even coordinate |y| (lifted, polished) and the three largest coordinates by name, Newton's residual and
the scaled condition number. |y| bounded as g -> 0 with s != 0: the limit is a stage-9 jet over (h*, 0, s*), i.e. an
(AX0)-type jet (second jet (0, h, 1, h, 2s - h)); |y| growing like a power of 1/|g|: the branch escapes.
Numerical (float64). usage: gedge_jet.py INDEX:DIRECTION:STEPS [...]
"""
import os, sys, json, time, math
os.environ['M81_STOPDELL'] = '0'
os.environ['M81_ROWEVERY'] = '1000000'
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M81'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M79', 'review'))
import arcs
from ref_et56 import Model56

TMP = os.path.join(ROOT, 'swarm', 'M79', 'scratch', 'tmp')


def main():
    arcs.init(os.path.join(ROOT, 'swarm', 'M81', 'starts.json'))
    M = Model56(evencore=os.path.join(TMP, 'evencore_q.pkl'))
    U = [M.names[i] for i in M.U]
    st_all = {r['index']: r for r in json.load(open(os.path.join(ROOT, 'swarm', 'M81', 'starts.json')))}
    for arg in sys.argv[1:]:
        idx, dn, K = arg.split(':'); idx = int(idx); K = int(K)
        st = st_all[idx]
        t0 = time.time()
        X0 = np.array([float(v) for v in st['X']])
        Y0, res, nd = arcs.TR.polish(np.concatenate([X0, [1.0]]).astype(complex), arcs.plane(11, 1.0))
        col = []
        out = arcs.track(Y0.real, 1 if dn == 'plus' else -1, K + 50, [float(v) for v in st['x25']], collect=col)
        print('# arc %d %s: re-tracked %d points, end %s, %.0f s' % (idx, dn, len(col), out.get('end'), time.time() - t0))
        if not col:
            continue
        gs = np.array([abs(Y[9]) for _, Y in col])
        print('#  last point: h %.6f g %.3e s %.6f |X| %.2e' % (col[-1][1][11], col[-1][1][9], col[-1][1][10],
                                                                 np.max(np.abs(col[-1][1][:11]))))
        print('#  %5s %10s %10s %10s %9s %9s %9s %9s %8s %8s  largest coordinates' %
              ('step', 'h', 'g', 's', '|v|', '|X|', '|y|lift', '|y|pol', 'res', 'cond'))
        done = set()
        for e in np.arange(-1.0, -7.01, -0.5):
            k = int(np.argmin(np.abs(np.log10(gs + 1e-300) - e)))
            if k in done or abs(math.log10(gs[k] + 1e-300) - e) > 0.25:
                continue
            done.add(k)
            step, Y = col[k]
            h = float(Y[11]); X = Y[:11].astype(complex); g, s = X[9], X[10]
            try:
                y = M.lift(X, h)
                I, d25, d26 = M.choose_I(y, h, g, s)
                w = M.init_w(y, h, g, s, I)
                z = np.concatenate([y, w, [g, s]])
                z, res, last, cond = M.newton64(z, h, I, its=12)
            except Exception as ex:
                print('#  %5d failed: %s' % (step, ex)); continue
            yN = z[:28]
            q = 2 * M.ev_q(M.xfull(yN, h, z[54], z[55]))
            v = (q + 4 * h * z[55], -q + (z[54] - 4 * h) * z[55])
            top = np.argsort(-np.abs(yN))[:3]
            print('   %5d %10.6f %10.3e %10.6f %9.2e %9.2e %9.2e %9.2e %8.1e %8.1e  %s' % (
                step, h, z[54].real, z[55].real, abs(complex(v[0])) + abs(complex(v[1])), np.max(np.abs(X)),
                np.max(np.abs(y)), np.max(np.abs(yN)), res, cond,
                ' '.join('%s=%.2e' % (U[i], yN[i].real) for i in top)), flush=True)


if __name__ == '__main__':
    main()
