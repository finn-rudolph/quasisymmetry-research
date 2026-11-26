"""Referee of M94: where a re-tracked half-arc ends (M81 tracker): end reason, smallest |g|, (h, s) there.
usage: ref_trackend.py IDX:DIR:STEPS ..."""
import os, sys, json
os.environ['M81_STOPDELL'] = '0'; os.environ['M81_ROWEVERY'] = '1000000'
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, ROOT); sys.path.insert(0, ROOT + '/swarm/M81')
import arcs
arcs.init(ROOT + '/swarm/M81/starts.json')
st_all = {r['index']: r for r in json.load(open(ROOT + '/swarm/M81/starts.json'))}
for a in sys.argv[1:]:
    idx, dn, K = a.split(':'); idx = int(idx); K = int(K)
    st = st_all[idx]
    X0 = np.array([float(v) for v in st['X']])
    Y0, res, nd = arcs.TR.polish(np.concatenate([X0, [1.0]]).astype(complex), arcs.plane(11, 1.0))
    col = []
    out = arcs.track(Y0.real, 1 if dn == 'plus' else -1, K, [float(v) for v in st['x25']], collect=col)
    gs = np.array([abs(Y[9]) for _, Y in col])
    k = int(np.argmin(gs))
    print(a, 'end', out.get('end'), 'points', len(col), 'min |g| %.3e at step %d of %d' % (gs[k], col[k][0], col[-1][0]),
          '(h, s) there (%.5f, %.5f); last |g| %.3e' % (col[k][1][11].real, col[k][1][10].real, gs[-1]))
