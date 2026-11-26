"""Referee of M94: the leading coefficients of Proposition P (b) on class-2 half-arcs, and the escape vectors.

Prediction from the exact vectors (ref_kappa6.py, reduced model):
  k0 = e7_1 - (6 e3_3 + 3 h^2) e8_3,
  k1 = e6_2 - (5/2)(2 e3_3 + h^2) e7_2 + c83 e8_3 + (5/2)(2 e3_3 + h^2)^2 e8_4,   kappa_6 = 30 g'(x0),
  y_hi ~ (C/g^2) k0 - (30 C/kappa_6)(1/g) k1 + ...   (class 2),     y_hi ~ (c'/g) k0 (class 1).
So on class 2:  g e6_2 / (g^2 e7_1) -> -30/kappa_6,  e7_2/e6_2 -> -(5/2)(2 e3_3 + h^2),
e8_4/e6_2 -> (5/2)(2 e3_3 + h^2)^2;  on both classes e8_3/e7_1 -> -(6 e3_3 + 3 h^2).
Re-tracks each half-arc with M81's tracker, lifts and polishes the points with |g| near 1e-3, 1e-4, 1e-5 (M94's
pipeline, float64) and prints measured against predicted ratios.  Numerical.
usage: ref_lead.py IDX:DIR:STEPS ...
"""
import os, sys, json
os.environ['M81_STOPDELL'] = '0'; os.environ['M81_ROWEVERY'] = '1000000'
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M81')); sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M79', 'review'))
import arcs
from ref_et56 import Model56
TMP = os.path.join(ROOT, 'swarm', 'M79', 'scratch', 'tmp')
arcs.init(os.path.join(ROOT, 'swarm', 'M81', 'starts.json'))
M = Model56(evencore=os.path.join(TMP, 'evencore_q.pkl'))
U = [M.names[i] for i in M.U]
ix = {n: i for i, n in enumerate(U)}
st_all = {r['index']: r for r in json.load(open(os.path.join(ROOT, 'swarm', 'M81', 'starts.json')))}
print('# arc | g | g e6_2/(g^2 e7_1) vs -30/kappa_6 | e7_2/e6_2 vs -(5/2)(2e3_3+h^2) | e8_4/e6_2 vs (5/2)(2e3_3+h^2)^2 | '
      'e8_3/e7_1 vs -(6e3_3+3h^2) | kappa_6')
for a in sys.argv[1:]:
    idx, dn, K = a.split(':'); idx = int(idx); K = int(K)
    st = st_all[idx]
    X0 = np.array([float(v) for v in st['X']])
    Y0, res, nd = arcs.TR.polish(np.concatenate([X0, [1.0]]).astype(complex), arcs.plane(11, 1.0))
    col = []
    arcs.track(Y0.real, 1 if dn == 'plus' else -1, K + 50, [float(v) for v in st['x25']], collect=col)
    gs = np.array([abs(Y[9]) for _, Y in col]); kmin = int(np.argmin(gs))
    for tgt in (1e-3, 1e-4, 1e-5):
        cand = [k for k in range(kmin + 1) if gs[k] > 0]
        k = min(cand, key=lambda k: abs(np.log10(gs[k]) - np.log10(tgt)))
        if abs(np.log10(gs[k]) - np.log10(tgt)) > 0.3:
            continue
        step, Y = col[k]
        h = float(Y[11]); Xk = Y[:11].astype(complex); g, s = Xk[9], Xk[10]
        try:
            y = M.lift(Xk, h); I, d25, d26 = M.choose_I(y, h, g, s); w = M.init_w(y, h, g, s, I)
            z, res, last, cond = M.newton64(np.concatenate([y, w, [g, s]]), h, I, its=12)
        except Exception as ex:
            print('%6d %-5s | lift failed %s' % (idx, dn, ex)); continue
        yy = z[:28].real; gg = z[54].real; ss = z[55].real
        e = lambda n: yy[ix[n]]
        L = 2 * e('e3_3') + h * h
        kap = -120 * (3 * e('e3_0') - e('e3_2') + 2 * (h - ss) * e('e3_3') + h * h * (h - ss))
        print('%6d %-5s | %+.2e | %+.4f vs %+.4f | %+.4f vs %+.4f | %+.4f vs %+.4f | %+.4f vs %+.4f | %+.4f' % (
            idx, dn, gg, gg * e('e6_2') / (gg * gg * e('e7_1')), -30 / kap, e('e7_2') / e('e6_2'), -2.5 * L,
            e('e8_4') / e('e6_2'), 2.5 * L * L, e('e8_3') / e('e7_1'), -(6 * e('e3_3') + 3 * h * h), kap), flush=True)
