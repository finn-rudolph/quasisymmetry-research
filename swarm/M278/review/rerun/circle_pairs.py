"""M278. Circle fibre, n != 0: how the transported pairs enter the rows on constant data, with free shear. Exact.

Engine: X162's Cartesian disk (swarm/X162/cartesian.py, ACCEPTED b29712d1). Constant data: k constant (p = x),
x constant (Riccati: x^2 + n^2 (1 - k^-4) + 2 n Y / K = 0 fixes Y = T0), all higher jets of p and T zero.
  (1) Q2 contains neither j2 nor any quadratic/cubic pair; with a first pair (plateau rows) Q2 = Q2_0 + (2/3)(x a + n b).
  (2) with free shear and no first pair: C32 = C32_0 - d/2, independent of the cubic pairs.
  (3) with free shear and no first or second pair: 5 C43 = 5 C43_0 + 3 c3 - a3, 5 C42 = 5 C42_0 + b3 - 9 d3.
Here *_0 are polynomials in the constants only. Since D(a + i b) = i m n (a + i b) with n != 0, a row that vanishes
identically in l forces the pairs to vanish one after the other.
"""
import sys
sys.path.insert(0, "swarm/X162")
import cartesian as C
from flint import fmpq

g, u, v, q = C.g, C.u, C.v, C.q
PAIRS = "a b c d a3 b3 c3 d3".split()


def rows_shear():
    orig = C.data
    def data(top, plateau):
        S, beta, I, G, om = orig(top, plateau)
        beta = dict(beta)
        beta[2] = beta[2] + g['c']*(u*u - v*v) + 2*g['d']*u*v
        beta[3] = beta[3] + q*(g['a3']*u + g['b3']*v) + g['c3']*(u**3 - 3*u*v*v) + g['d3']*(3*u*u*v - v**3)
        return S, beta, I, G, om
    C.data = data
    rows = C.raw(4, plateau=False)
    C.data = orig
    return rows


def constant_data(f):
    k, ki, n, ni, x = g['k'], g['ki'], g['nu'], g['ni'], g['x']
    Y = C.red(-(x*x + n*n*(1 - ki**4))*k*k*ni/2)
    sub = dict(g)
    sub['P0'], sub['T0'] = x, Y
    for i in range(1, 13):
        sub[f'P{i}'] = C.zero
        sub[f'T{i}'] = C.zero
    return C.red(f.compose(*[sub[nm] for nm in C.names]))


def without(f, names):
    sub = dict(g)
    for nm in names:
        sub[nm] = C.zero
    return C.red(f.compose(*[sub[nm] for nm in C.names]))


def has(f, names):
    deg = dict(zip(C.names, f.degrees()))
    return [nm for nm in names if deg[nm] > 0]


x, n = g['x'], g['nu']
P = {key: constant_data(f) for key, f in C.raw(4, plateau=True).items()}
S = {key: constant_data(f) for key, f in rows_shear().items()}
print('rows with shear on constant data, terms:', {key: len(f) for key, f in S.items()})

# (1)
assert not has(S['Q2'], ['j2', 'j4'] + PAIRS)
assert S['Q2'] == without(P['Q2'], ['a', 'b'])
assert C.red(3*(P['Q2'] - without(P['Q2'], ['a', 'b'])) - 2*(x*g['a'] + n*g['b'])) == 0
print('(1) Q2 has no shear; 3 (Q2 - Q2_0) = 2 (x a + n b)')
# (2)
assert not has(S['C32'], ['a3', 'b3', 'c3', 'd3'])
base = without(S['C32'], ['c', 'd'])
assert C.red(2*(S['C32'] - base) + g['d']) == 0 and has(base, ['j2']) == ['j2']
print('(2) C32 = C32_0 - d/2 with free shear; C32_0 contains j2 and no pair')
# (3)
S0 = {key: without(f, ['c', 'd']) for key, f in S.items()}
cubic = ['a3', 'b3', 'c3', 'd3']
b43, b42 = without(S0['C43'], cubic), without(S0['C42'], cubic)
assert C.red(5*(S0['C43'] - b43) - 3*g['c3'] + g['a3']) == 0
assert C.red(5*(S0['C42'] - b42) - g['b3'] + 9*g['d3']) == 0
print('(3) 5 (C43 - C43_0) = 3 c3 - a3 and 5 (C42 - C42_0) = b3 - 9 d3 with free shear')
print('    C43_0 depends on shear:', bool(has(b43, ['j2'])), '; C42_0 depends on shear:', bool(has(b42, ['j2'])))
for key in ('Q3', 'Q4'):
    print(f'    {key}: pair variables present with shear: {has(S[key], PAIRS)}')
print('PASS: on constant data every pair enters its first row linearly with a nonzero constant coefficient, shear or not')
