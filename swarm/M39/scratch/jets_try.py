import json, os, sys, time, importlib.util
import numpy as np
from fractions import Fraction
from qslib.engines.jetsys import JetSys, monomials
D = 'swarm/M39/qslib/tests/data/'
t0 = time.time()
S = JetSys(9)
print('JetSys(9): n', S.n, 'm', S.m, 'bil', len(S.bil), '%.1fs' % (time.time() - t0))
# M36 certified jet, exact residual of the stored decimals
d = json.load(open(D + 'm36_real_jet9_a.json'))
X = [Fraction(0)] * S.n
for k, v in d['chi'].items():
    X[S.ic[tuple(int(t) for t in k.split(','))]] = Fraction(v)
for c in range(3):
    for k, v in d['u'][c].items():
        X[S.iu[c][tuple(int(t) for t in k.split(','))]] = Fraction(v)
t0 = time.time()
r = S.residual_exact(X)
print('M36 jet: max |residual| over %d equations: %.3e (%.1fs); nonzero unknowns %d' % (len(r), float(max(abs(v) for v in r)), time.time() - t0, sum(1 for v in X if v)))
Xf = np.array([float(v) for v in X]); print('  float64 residual', np.abs(S.residual(Xf)).max())
# strain / W of this jet? second_jet
print('  second_jet', S.second_jet(Xf) if hasattr(S, 'second_jet') else None)
spec = importlib.util.spec_from_file_location('m16_vj', 'swarm/M16/vj.py'); vj = importlib.util.module_from_spec(spec); spec.loader.exec_module(vj)
st = vj.Stage(9)
for name, fn in (('X3', 'x3_certcenter_decimal.json'), ('X12', 'x12_optimized_certificate_center.json')):
    dd = json.load(open(D + fn))
    Xv = np.array([float(c) for c in dd['coefficients']])
    chi, u = st.fields(Xv)
    mons = st.R.mons
    Xj = np.zeros(S.n)
    for i, m in enumerate(mons):
        if 1 <= sum(m) <= 9:
            Xj[S.ic[m]] = chi[i]
        for c in range(3):
            if sum(m) <= 8:
                Xj[S.iu[c][m]] = u[c][i]
    R = S.residual(Xj)
    Rg = st.R
    gch = [Rg.d(chi, k) for k in range(3)]
    F = sum(Rg.mul(g, g) for g in gch)
    uF = sum(Rg.mul(u[k], Rg.d(F, k)) for k in range(3))
    Phi = sum(Rg.d(Rg.d(uF, k), k) for k in range(3))
    q10 = max(abs(Phi[i]) for i, m in enumerate(mons) if sum(m) == 6)
    low = max(abs(Phi[i]) for i, m in enumerate(mons) if sum(m) <= 5)
    print('%s: max |R| %.2e over %d eqs; |Xj| max %.3g; q10 max %.9g; lower degrees %.1e; vj residual: %s' % (name, np.abs(R).max(), len(R), np.abs(Xj).max(), q10, low, [m for m in dir(st) if not m.startswith('_')][:14]))
