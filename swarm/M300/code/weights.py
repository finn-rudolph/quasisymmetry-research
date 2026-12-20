"""M300: all scaling symmetries of the field X and Xi_4 (X64's export): the null space of the homogeneity conditions
with every weight free (9 state variables, 7 constants, time, Xi_4)."""
import json
import numpy as np
import sympy as sp
d = json.load(open('swarm/X64/lane/r4_exact.json'))
names = ['K0', 'Kb0', 'g0', 'gb0', 'Q0', 'Qb0', 'Q1', 'Qb1', 'J', 'hF', 'hFF', 'omF', 'omG', 'lFF', 'lFG', 'lGG', 't', 'Xi']
ix = {n: i for i, n in enumerate(names)}
INV = {'u0': 'K0', 'ub0': 'Kb0', 'q0': 'Q0', 'qb0': 'Qb0'}
rows = []


def vec(pairs):
    r = [0] * len(names)
    for n, c in pairs:
        r[ix[n]] += c
    return r


def eq(a, b):
    rows.append([x - y for x, y in zip(vec(a), vec(b))])


def termw(mons):
    r = []
    for v, e in mons:
        if v == 'I':
            continue
        r.append((INV[v], -e) if v in INV else (v, e))
    return r


eq([('K0', 1), ('t', -1)], [('g0', 1)]); eq([('g0', 1)], [('Kb0', 1), ('Q0', 1)])
eq([('Kb0', 1), ('t', -1)], [('gb0', 1)]); eq([('gb0', 1)], [('K0', 1), ('Qb0', 1)])
eq([('g0', 1), ('t', -1)], [('hF', 1), ('K0', 1)]); eq([('hF', 1), ('K0', 1)], [('gb0', 1), ('Q0', 1)])
eq([('gb0', 1), ('t', -1)], [('hF', 1), ('Kb0', 1)]); eq([('hF', 1), ('Kb0', 1)], [('g0', 1), ('Qb0', 1)])
eq([('Q1', 1)], [('Q0', 1), ('t', -1)]); eq([('Qb1', 1)], [('Qb0', 1), ('t', -1)])
eq([('J', 1)], [('Qb0', 1), ('Q0', 1), ('t', -2)])
for key, tgt in (('Q2', [('Q1', 1), ('t', -1)]), ('Qb2', [('Qb1', 1), ('t', -1)]), ('ImQQ3', [('J', 1), ('t', -1)]), ('Xi', [('Xi', 1)])):
    for num, den, mons in d[key]:
        eq(termw(mons), tgt)
M = sp.Matrix(rows)
ns = M.nullspace()
print('homogeneity conditions: %d rows, rank %d, null space dimension %d' % (M.rows, M.rank(), len(ns)))
for v in ns:
    v = v * sp.ilcm(*[sp.fraction(x)[1] for x in v])
    print('  ', {n: int(x) for n, x in zip(names, v) if x != 0})
