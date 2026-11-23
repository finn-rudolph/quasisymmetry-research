"""Referee of M79: my complex evaluation of the 56 x 56 system 'ET' (ref_et56.Acb56) against M65's real one
(swarm/M65/m65_et.py, Model.sys_ET, accepted in M65 REVIEW verdict 4) at M65's certified real E_T point
(swarm/M65/runs/etcert_ET1_k22.json), with M65's column set I = M56's QModel.I: residuals and Jacobians must agree
to working precision.  usage: ref_vs_m65.py
"""
import sys, os, json, time
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'M65'))
import flint
from flint import arb, acb, fmpq
import m65_et as E
from ref_et56 import Model56, Acb56

flint.ctx.prec = 300
t0 = time.time()
Mo = E.Model()
I = list(Mo.QM.I)
d = json.load(open('swarm/M65/runs/etcert_ET1_k22.json'))
z = [E.F2q(Fraction(x)) for x in d['z']]
h = E.F2q(Fraction(d['h']))
R1, J1, _ = Mo.sys_ET([arb(x) for x in z], arb(h))
M = Model56()
A = Acb56(M)
flint.ctx.prec = 300
R2, J2, _ = A.system([acb(arb(x)) for x in z], acb(arb(h)), I)
dr = max(float(abs(acb(a) - b).upper()) for a, b in zip(R1, R2))
sr = max(float(abs(a).upper()) for a in R1) + 1e-300
dj = max(float(abs(acb(J1[i][j]) - J2[i][j]).upper()) for i in range(56) for j in range(56))
sj = max(float(abs(J1[i][j]).upper()) for i in range(56) for j in range(56))
print('M65 point (h, g, s) = (1, %s, %s); M56 columns I = %s' % (d['gf'], d['sf'], I))
print('max |R_M65 - R_mine| = %.1e (max |R| %.1e: both at the certified zero); max |J_M65 - J_mine| = %.1e '
      'relative to max |J| %.1e: %.1e  (%.0fs)' % (dr, sr, dj, sj, dj / sj, time.time() - t0))
