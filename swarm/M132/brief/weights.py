"""M132 brief writer: the weighted homogeneity (dilation) of M126's level-<=4 field, from X64's exact export.

Unknown integer weights w(x) for the 9 state variables and the 7 constants such that every right-hand side
x_i' = f_i is homogeneous of weight w(x_i) + 1 (d/ds has weight 1) and Xi_4 is homogeneous. Prints the solution
space and the weights of the five symmetric constants and of the Fix coordinates (k, gam, bet, rho).
"""
import json, sys
from pathlib import Path
import sympy as sp

ROOT = Path(__file__).resolve().parents[3]
d = json.loads((ROOT / 'swarm/X64/lane/r4_exact.json').read_text())
STATE = ('K0', 'Kb0', 'g0', 'gb0', 'Q0', 'Qb0', 'Q1', 'Qb1', 'J')
PARAM = ('hF', 'hFF', 'omF', 'omG', 'lFF', 'lFG', 'lGG')
INV = {'u0': 'K0', 'ub0': 'Kb0', 'q0': 'Q0', 'qb0': 'Qb0'}
names = STATE + PARAM + ('wXi', 'one')
W = {n: sp.Symbol('w_' + n) for n in names}
W['one'] = 1


def wt(factors):
    s = 0
    for v, e in factors:
        if v == 'I':
            continue
        if v in INV:
            s -= e * W[INV[v]]
        else:
            s += e * W[v]
    return s


eqs = set()
# raw field (r4_mod.raw_rhs): K' = g - 2 Kb Q ; g' = hF K - 2 gb Q ; Q' = Q1 ; Q1' = Q2 ; J' = (Q2 Qb1 - Qb2 Q1)/(2i) + ImQQ3
for lhs, rhs in [('K0', ['g0']), ('K0', ['Kb0', 'Q0']), ('g0', ['hF', 'K0']), ('g0', ['gb0', 'Q0']),
                 ('Kb0', ['gb0']), ('Kb0', ['K0', 'Qb0']), ('gb0', ['hF', 'Kb0']), ('gb0', ['g0', 'Qb0']),
                 ('Q0', ['Q1']), ('Qb0', ['Qb1'])]:
    eqs.add(sp.expand(W[lhs] + 1 - sum(W[x] for x in rhs)))
for key, lhs in [('Q2', 'Q1'), ('Qb2', 'Qb1')]:
    for n, dd, f in d[key]:
        eqs.add(sp.expand(W[lhs] + 1 - wt(f)))
for n, dd, f in d['ImQQ3']:
    eqs.add(sp.expand(W['J'] + 1 - wt(f)))
eqs.add(sp.expand(W['J'] + 1 - (W['Q1'] + 1 + W['Qb1'])))   # Q2 Qb1 term
for n, dd, f in d['Xi']:
    eqs.add(sp.expand(W['wXi'] - wt(f)))
unk = [W[n] for n in names if n != 'one']
sol = sp.solve(list(eqs), unk, dict=True)
print('number of distinct weight equations:', len(eqs))
print('solution:', sol)
s = sol[0]
for n in names[:-1]:
    print('  w(%s) = %s' % (n, sp.simplify(W[n].subs(s))))
