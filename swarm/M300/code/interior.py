"""M300: the interior end points of a scan (|gam|, |bet| >= 0.01, hF <= -0.01): scaled residual, the unscaled
first condition xi_2 relative to Xi_4, the radius of convergence of the series of Q (root test, orders 10..20), the
nearest complex zero of Q estimated from the series of 1/Q, and |KC|.  Control rows: the conic and P*.
Usage: swarm/sw run M300 swarm/M300/code/interior.py <file.jsonl> [n]
"""
import json
import sys

import numpy as np

sys.path.insert(0, 'swarm/M300/code')
import eng  # noqa: E402
import lm as L  # noqa: E402
import pts  # noqa: E402

np.set_printoptions(linewidth=170, precision=3)


def report(label, w):
    w = np.array(w, float)[None]
    z = np.concatenate([np.ones((1, 1)), w], axis=1)
    X, xi, aux = eng.series_np(z, 20)
    r, kn = L.F(w, deflate=False)
    J = L.jac(w, deflate=False)
    D = 1 / np.sqrt(np.sum(J**2, axis=2))
    res = np.sqrt(np.sum((r * D)**2))
    q = np.abs(X[4, 0, 1:])
    rq = np.median([q[n - 1]**(-1.0 / n) for n in range(10, 21) if q[n - 1] > 0])
    v = np.abs(X[11, 0, 1:])                        # series of 1/Q: radius = distance to the nearest zero of Q
    rv = np.median([v[n - 1]**(-1.0 / n) for n in range(10, 21) if v[n - 1] > 0])
    print('%-28s scaled res %.1e | xi_2/Xi_4 %+.1e | radius: Q %.3f, 1/Q %.3f | |KC| %.3f | w = %s'
          % (label, res, xi[0, 2] / xi[0, 0], rq, rv, kn[0], np.array2string(w[0], precision=4)))


zc = [float(x) for x in pts.conic()[0]]
report('conic', L.to_k1(zc))
report('P*', [float(x) for x in pts.pstar(1, 1)][1:])
C = [json.loads(line) for line in open(sys.argv[1])]
n = int(sys.argv[2]) if len(sys.argv) > 2 else 12
inner = [x for x in C if abs(x['w'][0]) >= 0.01 and abs(x['w'][1]) >= 0.01 and x['w'][3] <= -0.01 and not x.get('at_floor', False)]
inner.sort(key=lambda x: x['res'])
print('%s: %d end points below 1e-6, %d interior' % (sys.argv[1], len(C), len(inner)))
for i, x in enumerate(inner[:n]):
    report('[%d] float res %.1e' % (i, x['res']), x['w'][:8])
