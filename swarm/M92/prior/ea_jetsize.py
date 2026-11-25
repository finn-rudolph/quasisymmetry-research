"""M92 prior-art check: does the full stage-9 jet stay finite along an E_T branch as s -> 0?

For a path of ea_limits.py (same union point, same gamma), re-track M70's kernel form (etfast/trk, M79) to the stage
values t_k, lift each point to the 28 even coordinates by M70's back-substitution, and polish it as a zero of M65's raw
56 x 56 system 'ET' at fixed h = h_k (Model56 of swarm/M79/review/ref_et56.py: no cores, no division by s). Prints
s, q, |y| (the largest even coordinate), Newton's residual and condition per stage. |y| bounded as s -> 0 with q -> q*
!= 0 means a point of E_A; |y| growing like a power of 1/s means the branch leaves every compact set of jets (an
escaping sheet of the cover), whose limit is not a jet over s = 0.
usage: ea_jetsize.py JSONL index [index ...]
"""
import sys, os, json
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M79', 'review'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M79'))
from ref_et56 import Model56
from etfast import ETFast, PlaneSys
from trk import Tracker, ylift

src = sys.argv[1]; want = set(int(a) for a in sys.argv[2:])
TMP = os.path.join(ROOT, 'swarm', 'M79', 'scratch', 'tmp')
M = Model56(evencore=os.path.join(TMP, 'evencore_q.pkl'))
S = ETFast(TMP); PS = PlaneSys(S); T = Tracker(PS, maxsteps=6000)
U = np.load(os.path.join(ROOT, 'swarm', 'M79', 'scratch', 'union_final.npy'))
for line in open(src):
    r = json.loads(line)
    if r['index'] not in want:
        continue
    gamma = complex(*r['gamma'])
    p0 = np.array([1, 0, 0, 1], dtype=complex); p1 = np.array([0, 0, gamma, 0], dtype=complex)
    Y = ylift(U[r['index']], 1.0); Y, _, _ = T.polish(Y, p0)
    t = 0.0
    print('index %d class %s' % (r['index'], r['class']))
    for stg in r['stages']:
        Y1, _ = T.edge(Y, (1 - t) * p0 + t * p1, (1 - stg['t']) * p0 + stg['t'] * p1)
        if Y1 is None:
            print('  re-track failed'); break
        Y = Y1; t = stg['t']
        h = Y[11]; X = Y[:11]; g, s = X[9], X[10]
        y = M.lift(X, h)
        I, d25, d26 = M.choose_I(y, h, g, s)
        w = M.init_w(y, h, g, s, I)
        z = np.concatenate([y, w, [g, s]])
        z, res, last, cond = M.newton64(z, h, I, its=12)
        yN = z[:28]
        q = 2 * M.ev_q(M.xfull(yN, h, z[54], z[55]))
        print('  t=1-%.1e  s=%.2e  q=%.4e  |y| lift %.3e polished %.3e  res %.1e  cond %.1e  (h, g)=(%s, %s)' % (
            1 - t, abs(z[55]), abs(q), float(np.max(np.abs(y))), float(np.max(np.abs(yN))), res, cond,
            np.round(h, 5), np.round(z[54], 5)), flush=True)
