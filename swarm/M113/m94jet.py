"""M113: positive control with s != 0.  Rebuilds M94's certified real (AX0) stage-9 jet (arc 52560 minus; the
pipeline of swarm/M94/ax0cert.py, unchanged, 600 bits) and checks it with stmt.py (the statement's definitions) in
ball arithmetic: it must be a real invariant stage-9 jet in normal form with W(0) = 0, s != 0, g_1 != 0, i.e. a point
of J_9(h, s, g_1) with s != 0 (stage 9 does not suffice, knowledge graph 6aa2ca0d).  The jet's level-9 part is a
least-squares solve at the midpoints (as in ax0cert.py), so the stage-9 residuals are numerical (expected ~1e-170).
usage: swarm/sw run M113 swarm/M113/m94jet.py
"""
import os, sys, json
from fractions import Fraction
ROOT = os.getcwd()
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M94')); sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M113'))
os.environ['M81_STOPDELL'] = '0'; os.environ['M81_ROWEVERY'] = '1000000'
import numpy as np
import flint
from flint import arb
flint.ctx.prec = 600
import ax0cert
from ax0cert import arcs, Model56, QModel, Jet9, newton_ax0, krawczyk, TMP
import stmt

M = Model56(evencore=os.path.join(TMP, 'evencore_q.pkl'))
QM = QModel(); J9 = Jet9()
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
Xj, r9 = J9.taylor(vala)
chi_p, u_p = J9.polys(Xj)
chi = {}
for d in chi_p:
    chi.update(d)
u = [{}, {}, {}]
for c in range(3):
    for d in u_p[c]:
        u[c].update(d)
out = os.path.join(ROOT, 'swarm', 'M113', 'runs', 'm94jet_52560m.txt')
os.makedirs(os.path.dirname(out), exist_ok=True)
with open(out, 'w') as f:
    f.write('# M94 certified (AX0) stage-9 jet, arc 52560 minus, midpoints at 600 bits: name a b c value\n')
    for m, v in sorted(chi.items()):
        f.write('chi %d %d %d %s\n' % (m + (v.mid().str(170, radius=False),)))
    for c in range(3):
        for m, v in sorted(u[c].items()):
            f.write('u%s %d %d %d %s\n' % (('xyz'[c],) + m + (v.mid().str(170, radius=False),)))
print('jet written to', out)


class AK:
    zero = arb(0); one = arb(1)
    c = staticmethod(lambda q: arb(q.numerator) / q.denominator)
    iszero = staticmethod(lambda v: abs(float(v.mid())) < 1e-150)


L = 9
chi = {m: arb(v.mid()) for m, v in chi.items()}
u = [{m: arb(v.mid()) for m, v in c.items()} for c in u]
bad = stmt.check_spaces(chi, u, L, AK)
resid = stmt.stage_residuals(chi, u, L, AK)
rmax = max(abs(float(v.mid())) for v in resid.values())
nf = stmt.normal_form(chi, u, AK)
hh, ss, g1 = stmt.parameters(chi, u, AK)
Wl = stmt.W_line(chi, AK, 1)
T = stmt.targets(chi, u, AK)
print('stmt: spaces %s; %d stage-9 coefficients, max |residual| %.1e' % (bad or 'ok', len(resid), rmax))
print('stmt: (N1)-(N4): ' + ', '.join('%s %.1e' % (k, abs(float(v.mid()))) for k, v in nf.items()))
print('stmt: h = %s, s = %s, g_1 = %s' % (hh.str(20, radius=False), ss.str(25, radius=False), g1.str(20, radius=False)))
print('stmt: W(x,0,0) = %.1e + %s x + O(x^2)' % (float(Wl[0].mid()), Wl[1].str(20, radius=False)))
print('stmt: targets ' + ', '.join('%s %.4e' % (k, float(v.mid())) for k, v in T.items()))
okall = (not bad and rmax < 1e-150 and all(abs(float(v.mid())) < 1e-150 for v in nf.values())
         and abs(float(ss.mid())) > 0.1 and abs(float(g1.mid())) > 0.1)
print('RESULT: the certified jet is a point of J_9(h, s, g_1) with s g_1 != 0 under stmt\'s definitions:', okall)
sys.exit(0 if okall else 3)
