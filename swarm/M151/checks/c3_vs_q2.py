"""M151 check (group 4): the level-3 polynomial C_3 (M150 source_rows/C3.txt = X64 polys/C3.txt) against the
second-order condition Q2 of M23 Theorem 2 (swarm/M23/theorem.md; X28's re-derivation of the Garren-Boozer
expansion with prescribed QS |B| = 1 + r cos(theta) + r^2 (b20 u^2 + b11 u v + b02 v^2), eta = 1, g = 1).

Dictionary (all exact; derived in NOTES.md, group 4):
  Frenet -> Bishop at a point where the Bishop angle alpha = 0 (C_3 is invariant under constant frame rotations,
  M150 brief check_c3.py), alpha' = tau:
    K = kappa,  Q = -(P + i T)/2 * e^{2 i alpha},  g = K' + 2 conj(K) Q = nu (kappa sigma - i/kappa)
  constants (M151 boozer_level3.py, lam = nu, etabar = 1, G0 = 1):
    hF = -nu^2, omF = 3 + B20 + 3 B2c, omG = -3 B2s/nu, hFF = -nu^2 (9/2 + 3 B2c - B20),
    B20 = (b20 + b02)/2, B2c = (b20 - b02)/2, B2s = b11/2.
  M23: P = kappa'/kappa - nu sigma, T = tau + nu/kappa^2, w = kappa'/kappa.
"""
import sympy as sp

kap, nu = sp.symbols('kappa nu', nonzero=True)
w, P, P1, P2, T, T1, T2, b20, b11, b02 = sp.symbols('w P P1 P2 T T1 T2 b20 b11 b02')
I = sp.I
sig = (w - P) / nu
tau = T - nu / kap**2
tau1 = T1 + 2 * nu * w / kap**2          # d/ds (nu/kappa^2) = -2 nu w/kappa^2, so tau' = T' + 2 nu w/kappa^2
Z0, Z1, Z2 = P + I * T, P1 + I * T1, P2 + I * T2
A0 = -Z0 / 2
A1 = -Z1 / 2 - I * tau * Z0
A2 = -Z2 / 2 - I * tau1 * Z0 - 2 * I * tau * Z1 + 2 * tau**2 * Z0
g = nu * (kap * sig - I / kap)
conj = lambda e: e.subs(I, -I)
B20, B2c, B2s = (b20 + b02) / 2, (b20 - b02) / 2, b11 / 2
sub = dict(K0=kap, Kb0=kap, g0=g, gb0=conj(g), Q0=A0, Q1=A1, Q2=A2, Qb0=conj(A0), Qb1=conj(A1), Qb2=conj(A2),
           hF=-nu**2, hFF=-nu**2 * (sp.Rational(9, 2) + 3 * B2c - B20), omF=3 + B20 + 3 * B2c, omG=-3 * B2s / nu)
src = open('/home/d92/Code/mhd/swarm/M150/attach/source_rows/C3.txt').read()
names = {k: sp.Symbol(k) for k in sub}
C3 = sp.sympify(src, locals=names)
C3d = sp.expand(C3.subs({names[k]: v for k, v in sub.items()}, simultaneous=True))
# M23 Theorem 2 display, verbatim transcription (check_thm2.py)
f = sp.Rational
a2 = 1 / kap**2; a4 = a2**2; kap2 = kap**2
Th = (P**2 + T**2) / 2; Th1 = P * P1 + T * T1; Th2 = P * P2 + P1**2 + T * T2 + T1**2
Q2m = (f(8, 3) * Th2 + f(4, 3) * w * (Th1 + 2 * P * Th) - f(20, 3) * P * Th1 - f(8, 3) * P * P * Th
       + (f(16, 3) * nu**2 * a4 + f(4, 3) * nu**2 - 8 * nu * a2 * T) * Th + f(4, 3) * nu * a2 * (P1 * T - P * T1) - 4 * nu * T
       + f(2, 3) * kap2 * (P1 - 2 * P * P + w * P + w * w) - f(1, 3) * nu**2 * kap2 + f(2, 3) * nu**2 * a2
       + b20 * (-f(4, 3) * nu**2 * a2 + f(2, 3) * nu**2 * kap2 - f(4, 3) * kap2 * (w - P)**2 + f(16, 3) * nu * T)
       + b02 * (f(2, 3) * nu**2 * a2 - f(4, 3) * nu**2 * kap2 + f(2, 3) * kap2 * (w - P)**2 - f(8, 3) * nu * T)
       + b11 * (-4 * nu * a2 * P - 4 * (w - P) * T - 2 * nu * kap2 * (w - P)))
re = sp.expand((C3d + conj(C3d)) / 2); im = sp.expand((C3d - conj(C3d)) / (2 * I))
print('Im C3 == 0 after dictionary:', sp.simplify(im) == 0)
r = sp.factor(sp.together(re / sp.expand(Q2m)))
print('C3 / Q2(M23) =', r)
print('C3 - (3/2) kappa^2 Q2(M23) == 0 identically:', sp.expand(re - sp.Rational(3, 2) * kap**2 * Q2m) == 0)
# sharpness: the identity fails if the sign of b11 (orientation) or of omG is flipped
print('with b11 -> -b11 instead:', sp.expand(re.subs(b11, -b11) - sp.Rational(3, 2) * kap**2 * Q2m) == 0)
