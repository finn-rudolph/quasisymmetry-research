import sys, time, numpy as np
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import monodromy as M
M.init(sys.argv[1])
X0 = np.load(os.path.join(sys.argv[1], 'start_ET1.npy'))
t0 = time.time()
X, st = M.segment(X0.copy(), 1.0 + 0j, 1.49926 + 0j)
print('real track 1 -> 1.49926: g, s =', X[9], X[10], 'steps', st, '%.1fs' % (time.time() - t0), '(M65: 5.06899895, 1.47252629)')
t0 = time.time()
r = M.loop((X0, [1.0 + 0j, 1.05 + 0.05j, 1.05 - 0.05j, 1.0 + 0j], 'small'))
print('small loop: ok', r['ok'], 'res %.1e' % r['res'], 'steps', r['steps'], '%.1fs' % r['time'], 'returned to start:', M.wnorm(r['X'] - X0, X0) < 1e-6)
rng = np.random.default_rng(5)
for k in range(4):
    v = [1.0 + 0j]
    for _ in range(2):
        rr = np.exp(rng.uniform(np.log(0.3), np.log(3.0))); v.append(1.0 + rr * np.exp(2j * np.pi * rng.uniform()))
    v.append(1.0 + 0j)
    r = M.loop((X0, v, k))
    print('random loop', np.round(v, 3), 'ok', r['ok'], r.get('newton_ok'), '%.1e' % r.get('res', -1), 'steps', r['steps'], '%.1fs' % r['time'],
          'same' if r['ok'] and M.wnorm(r['X'] - X0, X0) < 1e-6 else ('g,s = %s %s' % (np.round(r['X'][9], 6), np.round(r['X'][10], 6)) if r['ok'] else 'fail'))
