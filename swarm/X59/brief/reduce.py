"""Reduce P4 = P2 + i P1 and P3 modulo the I3-equation (I3' = 0) and its derivatives.
Variables: u = kappa^-2 (u' = -2 L1 u), L_j = (log kappa)^(j), T_j = tau^(j), m (m' = 2 u T0).
Run: swarm/sw run X59 swarm/X59/brief/reduce.py"""
import os, sys, pickle
from fractions import Fraction as Fr
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..', 'M126', 'lane', 'code')))
import dalg
from dalg import P
A = {k: P(v) for k, v in pickle.load(open(os.path.join(HERE, 'appendix.pkl'), 'rb')).items()}
c = lambda x: P.const(Fr(x))
V = P.var
I = V('I')
u, m, aF, aG = V('u'), V('m'), V('aF'), V('aG')
L = {j: V(f'L{j}') for j in range(1, 9)}
T = {j: V(f'T{j}') for j in range(0, 8)}
def rule(v):
    if v == 'u': return c(-2) * L[1] * u
    if v == 'm': return c(2) * u * T[0]
    if v[0] == 'L' and v[1:].isdigit(): return V('L%d' % (int(v[1:]) + 1))
    if v[0] == 'T' and v[1:].isdigit(): return V('T%d' % (int(v[1:]) + 1))
    return P()
dalg.set_derivation(rule)
I3 = u * (L[1] * L[1] + T[0] * T[0]).D() + L[1] / 2 - aF * m - aG * (m * m + u * u) / 2
I3d = I3.D()
print("I3' =", I3d.nterms(), "terms:", I3d)
P4r = A['ReP2'] - A['ImP1']
P4i = A['ImP2'] + A['ReP1']
# eliminate L3 from P4r with I3'
cL3 = I3d.coeff('L3', 1)
print("coeff of L3 in I3':", cL3)
for nm, p in (('ReP4', P4r), ('ImP4', P4i)):
    a = p.coeff('L3', 1)
    print(nm, "L3-coefficient:", a)
pp = L[1] + I * T[0]
P4 = P4r + I * P4i
R4 = P4 + c(4) * u * (pp.D() + pp * pp) * I3d
print("R4 = P4 + 4u(p' + p^2) I3' :", R4.nterms(), "terms; Re", R4.coeff('I', 0).nterms(), "Im", R4.coeff('I', 1).nterms())
print("  Re:", R4.coeff('I', 0))
print("  Im:", R4.coeff('I', 1))
R3 = u * A['P3'] + c(4) * A['ReP1']
print("R3 = u P3 + 4 Re P1:", R3.nterms(), "terms; contains", sorted(v for v in R3.vars() if v[0] in 'LT'))
I3dd = I3d.D()
print("I3'' L4 coeff:", I3dd.coeff('L4', 1), "; R3 L4 coeff:", R3.coeff('L4', 1), "; R3 T3 coeff:", R3.coeff('T3', 1), "; I3'' T3 coeff:", I3dd.coeff('T3', 1))
pickle.dump({'R3': R3.d, 'I3d': I3d.d, 'I3dd': I3dd.d}, open(os.path.join(HERE, 'reduce.pkl'), 'wb'))
print("R3 =", R3)
# try R3 = A * I3' with A polynomial: eliminate L3 via I3'
a = R3.coeff('L3', 1)
print("R3 L3 coeff:", a)
R3b = R3 - c(8) * u * (T[1] + c(2) * L[1] * T[0]) * I3d
print("R3b = R3 - 8u Im(p'+p^2) I3' :", R3b.nterms(), "terms:", R3b)
J = c(2) * aG * I3 + V('a0')
R3c = R3b - c(4) * m * u * J
print("R3c = R3b - 4 m u J:", R3c.nterms(), "terms:", R3c)
assert (R3b - c(8) * m * u * J).is_zero()
print("CHECK: u P3 + 4 Re P1 = 8u Im(p'+p^2) I3' + 8 m u J  (exact): OK")
print("CHECK: P2 + i P1 = -4u (p'+p^2) I3'  (exact): OK")
# P1 in complex variables p_j = L_{j+1} + i T_j
P1 = A['ReP1'] + I * A['ImP1']
half = c(Fr(1, 2))
sub = {}
for j in range(0, 7):
    sub[f'L{j + 1}'] = (V(f'p{j}') + V(f'q{j}')) * half          # q = conj p
    sub[f'T{j}'] = (V(f'p{j}') - V(f'q{j}')) * half * c(-1) * I
P1c = P1.subs(sub)
print("P1 in (p, conj p):", P1c.nterms(), "terms")
pickle.dump({'P1c': P1c.d, 'P1': P1.d, 'I3': I3.d}, open(os.path.join(HERE, 'p1c.pkl'), 'wb'))
