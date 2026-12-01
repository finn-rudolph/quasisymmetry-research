"""X60 brief, first test T2 (exact, sympy): the level-3 condition in the hyperbolic variables of level 2.

Input: the level-3 polynomial C3 (35 monomials) as exported from M126's engine and confirmed term by term by an
independent derivation (swarm/M126/review/lanepolys/C3.txt; swarm/M126/REVIEW.md verdict 4).
Ring: K, Kb, g, gb, Q_j, Qb_j, constants hF, hFF, omF, omG; derivation (L2):
  K' = g - 2 Kb Q, g' = hF K - 2 gb Q (and conjugates), Q_j' = Q_{j+1}.
Claim (M126 result.md S3, checked there only numerically): with om0 = Im(Kb g), z = -gb/(om0 Kb) = a + i y,
  C3 = A0 - |K|^4 [ hFF - omF (om0^2 (y^2 - 3 a^2) + 2 hF) - 2 omG om0^3 a |z|^2 + d/ds( omG om0^2 |z|^2 - 2 omF om0 a ) ],
  A0 := C3 at hFF = omF = omG = 0.  Also y = 1/|K|^2.
Run: swarm/sw run X60 swarm/X60/brief/t2_level3_hyperbolic.py
"""
import os
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', '..', 'M126', 'review', 'lanepolys', 'C3.txt')
names = 'K0 Kb0 g0 gb0 hF hFF omF omG'.split() + [f'Q{j}' for j in range(6)] + [f'Qb{j}' for j in range(6)]
sy = {n: sp.Symbol(n) for n in names}
sy['I'] = sp.I
C3 = sp.sympify(open(SRC).read().strip(), locals=sy)
K, Kb, g, gb, hF, hFF, omF, omG = (sy[n] for n in 'K0 Kb0 g0 gb0 hF hFF omF omG'.split())
rule = {K: g - 2 * Kb * sy['Q0'], Kb: gb - 2 * K * sy['Qb0'], g: hF * K - 2 * gb * sy['Q0'],
        gb: hF * Kb - 2 * g * sy['Qb0']}
for j in range(5):
    rule[sy[f'Q{j}']] = sy[f'Q{j + 1}']
    rule[sy[f'Qb{j}']] = sy[f'Qb{j + 1}']


def d(e):
    return sum(sp.diff(e, v) * r for v, r in rule.items())


om0 = (Kb * g - K * gb) / (2 * sp.I)
z = -gb / (om0 * Kb)
zb = -g / (om0 * K)
a = (z + zb) / 2
y = (z - zb) / (2 * sp.I)
assert sp.simplify(y - 1 / (K * Kb)) == 0
A0 = C3.subs({hFF: 0, omF: 0, omG: 0})
bracket = (hFF - omF * (om0 ** 2 * (y ** 2 - 3 * a ** 2) + 2 * hF) - 2 * omG * om0 ** 3 * a * z * zb
           + d(omG * om0 ** 2 * z * zb - 2 * omF * om0 * a))
diff = sp.together(sp.expand(C3 - A0 + (K * Kb) ** 2 * bracket))
num = sp.expand(sp.numer(diff))
print('numerator of C3 - (A0 - |K|^4 [..]):', num)
assert num == 0
print('T2 PASS: level 3 = "A0/|K|^4 = hFF - omF P1(z) - omG P2(z) + d/ds(...)" holds exactly')
