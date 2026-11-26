"""Referee of M94: the certified (AX0) stage-9 jet of ax0cert.py, with g_1 = g'(x0) and kappa_6 enclosed on the box.

Reruns ax0cert.py's pipeline (arc 52560 minus, 600 bits, box 2^-150) and evaluates on the Krawczyk box X (interval
arithmetic, arb): kappa_6 = -120 (3 e3_0 - e3_2 + 2 (h - s) e3_3 + h^2 (h - s)) (ref_kappa6.py, exact on the reduced
Q-model) and g'(x0) = d_x W(0) / 2 from the Taylor jet of M40's map X0 (levels <= 6, no level-9 solve).  Both
enclosures exclude 0 iff the certified jet has a simple zero of g on the symmetry line (M34's g_1 != 0).
usage: ref_ax0box.py [PREC]
"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M94')); sys.path.insert(0, HERE)
os.environ['M81_STOPDELL'] = '0'; os.environ['M81_ROWEVERY'] = '1000000'
import numpy as np
import flint
from flint import arb
flint.ctx.prec = 600
import ax0cert
from ax0cert import arcs, Model56, QModel, Jet9, newton_ax0, krawczyk, TMP
from ref_kappa6_g1 import gprime   # noqa: E402  (sets 200 bits on import: reset below)
flint.ctx.prec = int(sys.argv[1]) if len(sys.argv) > 1 else 600

M = Model56(evencore=os.path.join(TMP, 'evencore_q.pkl'))
QM = QModel()
Un = [QM.names[i] for i in QM.U]
i71 = Un.index('e7_1'); i83 = Un.index('e8_3')
arcs.init(os.path.join(ROOT, 'swarm', 'M81', 'starts.json'))
st = {r['index']: r for r in json.load(open(os.path.join(ROOT, 'swarm', 'M81', 'starts.json')))}[52560]
X0 = np.array([float(v) for v in st['X']])
Y0, res, nd = arcs.TR.polish(np.concatenate([X0, [1.0]]).astype(complex), arcs.plane(11, 1.0))
col = []
arcs.track(Y0.real, -1, 450, [float(v) for v in st['x25']], collect=col)
gs = np.array([abs(Y[9]) for _, Y in col]); kmin = int(np.argmin(gs))
k = max([j for j in range(kmin + 1) if gs[j] > 2e-5] or [0])
step, Y = col[k]
h = float(Y[11]); Xk = Y[:11].astype(complex); g, s = Xk[9], Xk[10]
y = M.lift(Xk, h); I, d25, d26 = M.choose_I(y, h, g, s); w = M.init_w(y, h, g, s, I)
z, res, last, cond = M.newton64(np.concatenate([y, w, [g, s]]), h, I, its=12)
y0 = z[:28].copy(); y0[i71] = 0; y0[i83] = 0
y1, s1, r1, its, first = newton_ax0(M, y0, h, z[55], i71)
ha = arb(h)
ya, sa, vala, alast = QM.polish_ax0(y1.real, ha, s1.real)
ok, marg, X, cols = krawczyk(QM, ya, sa, ha, 150)
print('Krawczyk %s (margin %.2e) at h = %r; s in %s' % ('PASS' if ok else 'FAIL', marg, h, X[-1].str(25)))
valX = [arb(0)] * len(QM.names)
valX[QM.ih], valX[QM.ig] = ha, arb(0)
for c, v in zip(cols, X):
    valX[c] = v
v = {nm: valX[i] for i, nm in enumerate(QM.names)}
hh, ss = v['ph'], v['ps']
kap = -120 * (3 * v['e3_0'] - v['e3_2'] + 2 * (hh - ss) * v['e3_3'] + hh * hh * (hh - ss))
W0, g1 = gprime(valX)
print('on the box: kappa_6 in %s (excludes 0: %s)' % (kap.str(25), bool(kap.lower() > 0) or bool(kap.upper() < 0)))
print('on the box: g\'(x0) in %s (excludes 0: %s); W(0) in %s' % (g1.str(25), bool(g1.lower() > 0) or bool(g1.upper() < 0), W0.str(5)))
print('kappa_6 / g\'(x0) in %s' % (kap / g1).str(25))
