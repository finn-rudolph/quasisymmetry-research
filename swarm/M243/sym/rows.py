"""Pointwise identities behind the two rows (lane M243). Variables along the core:
k, x0..x3 (x = k'/k and derivatives), t0..t3 (torsion and derivatives), lam, gamma, E."""
import runpy, sympy as sp
nx = runpy.run_path('swarm/M243/sym/frame2_xform.py', run_name='x')
ns = nx['ns']
tox = nx['tox']
K, x0, x1, x2, x3, t0, t1, t2, t3, G1 = sp.symbols('k x0 x1 x2 x3 t0 t1 t2 t3 G1')
lam, gam, E = sp.symbols('lam gamma E')
w = K**2
y0, y1, y2 = t0 - lam / 2, t1, t2
Phi = 4 * (x0**2 + y0**2 + w / 4) + 3 * w
FV = sp.expand(K * tox(ns['dPhiL']))
FW = sp.expand(tox(ns['dPhiN']) / K)
C3V = sp.expand(K * tox(ns['dPhi3L']))
C3W = sp.expand(tox(ns['dPhi3N']) / K)
print('F_V =', sp.factor(FV))
print('C3_V =', sp.factor(C3V))
print('F_W =', FW)
print('C3_W =', sp.factor(C3W))
# derivative rule on jets
def D(e):
    return sp.expand(sp.diff(e, K) * K * x0 + sp.diff(e, x0) * x1 + sp.diff(e, x1) * x2 +
                     sp.diff(e, x2) * x3 + sp.diff(e, t0) * t1 + sp.diff(e, t1) * t2 +
                     sp.diff(e, t2) * t3)
Ef = x0**2 + y0**2 + w / 4
r = x0**2 + y0**2
Sgen = x0 * y1 - y0 * x1 + (Ef + r) * y0
wt = w * t0
print('(V1) F_V + 8 S\' + 6 (w tau)\' + 4 lam E\' =', sp.simplify(FV + 8 * D(Sgen) + 6 * D(wt) + 4 * lam * D(Ef)))
print('(V2) C3_V - 3 (w tau)\'\' =', sp.simplify(C3V - 3 * D(D(wt))))
# Z row with E constant: relations R0, R1, R2
Sc = x0 * y1 - y0 * x1 + (E + r) * y0
g = 2 * E**2 - lam**2 * E / 2
Gc = g + w**2 / 16 - (x1 - 2 * y0**2)**2 - (y1 + 2 * x0 * y0)**2 - lam * Sc
C = lam - gam / 2
h = 18 * w - 12 * lam * t0 + 18 * t0**2 + 6 * x0**2 - 6 * x1
FWg = FW.subs(G1, K * gam)
Z1 = sp.expand((FWg + 2 * Phi + 8 * (Gc / w - C * y0) - h) * w)
R0 = sp.expand(Ef - E)
R1 = D(Ef)
R2 = D(R1)
print('R1 =', R1)
print('R2 =', R2)
# reduce Z1 modulo R0, R1, R2 (ideal membership), find coefficients
Gb = sp.groebner([R0, R1, R2], x2, x1, E, gam, lam, K, x0, t0, t1, t2, order='lex')
q, rem = sp.reduced(Z1, list(Gb.exprs), x2, x1, E, gam, lam, K, x0, t0, t1, t2, order='lex')
print('Z1 * w remainder mod (R0,R1,R2):', sp.simplify(rem))
print('(Z2) -2 C3_W - 12 y (w tau)\'/w - h\' =', sp.simplify(-2 * C3W - 12 * y0 * D(wt) / w - D(h)))
