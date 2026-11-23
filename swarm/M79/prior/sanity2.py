import sys, time, numpy as np
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import monodromy as M
M.init(sys.argv[1])
X0 = np.load(os.path.join(sys.argv[1], 'start_ET1.npy'))
for v in ([1.0+0j, 0.405+0.1j, 0.3+0j, 0.405-0.1j, 1.0+0j], [1.0+0j, 2j, -2+0j, -2j, 1.0+0j], [1.0+0j, 3+3j, -3+3j, -3-3j, 3-3j, 1.0+0j]):
    r = M.loop((X0, v, 0))
    same = r['ok'] and M.wnorm(r['X'] - X0, X0) < 1e-6
    print('loop', v, 'ok', r['ok'], '%.1e' % r['res'] if 'res' in r else '', 'steps', r['steps'], '%.1fs' % r['time'], 'same' if same else (('NEW g,s = %s %s' % (np.round(r['X'][9], 6), np.round(r['X'][10], 6))) if r['ok'] else 'fail'), flush=True)
