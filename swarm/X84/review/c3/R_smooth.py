"""REVIEW_3 (referee): own frozen-speed check of the smooth two-moving conic exclusion (X84 fast.md, second section).

Frozen chart (e constant under E = e D): T = t, L = e/t, A = e x, F = (4 - omF) A^2 / T = -b4 A^2/T.
Units c, d, P = E c, V = E d (both positions moving), b4 = omF - 4 (unless o4); small n, L, A, F, T (weight 1),
E P = z = c n + P^2/c (n = z/c - u^2, u = P/c), E V = Y (from C3), E z = Y3 (from W11).
A raw monomial t^i x^a of jet order j -> T^(i - i0 + j0 - a - j) L^(j0 - a - j) A^a; T^-1 A^2 -> -F/b4.
Prints the weight-0 parts (must vanish: the smooth conic is exact) and the weight-1 columns in (n, L, A, F, T) of
W31, H30, W30, H41 (and the other rows), and the 4 x 4 (3 x 3 at omF = 4) determinant.
Usage: R_smooth.py [o4]
"""
import sys
import time
import sympy as sp
from pathlib import Path
from flint import fmpq
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'c2'))
from own_lib import TR, raw_table, solve_linear, PROFILES  # noqa: E402

o4 = 'o4' in sys.argv[1:]
t0 = time.time()
order = 1
units = ['c', 'd', 'P', 'V'] + ([] if o4 else ['b4'])
small = {'n': 1, 'L': 1, 'A': 1, 'T': 1} | ({} if o4 else {'F': 1})
params = [p for p in PROFILES if p != 'omF'] + ['Y', 'Y3']
r = TR(units, small, params, order + 1)
g = r.g
c, d, P, V, n, L, A, T = (g[s] for s in ('c', 'd', 'P', 'V', 'n', 'L', 'A', 'T'))
F = r.zero if o4 else g['F']
prof = {p: g[p] for p in PROFILES if p != 'omF'}
prof['omF'] = r.ctx.constant(4) if o4 else r.red(4 + g['b4'])
field = {}


def put(k, v):
    field[k] = r.red(v)
    if k in r.units:
        field['i' + k] = r.red(-field[k] * g['i' + k] ** 2)


def E(f):
    out = r.zero
    for k, v in field.items():
        if v != 0:
            df = f.derivative(k)
            if df != 0:
                out += r.red(df * v)
    return r.red(out)


e = r.red(T * L)
Hs = r.red(g['hF'] + 2 * g['b'] * T * (c - d) - g['b'] ** 2 * T**2)
z = r.red(c * n + P**2 * g['ic'])
put('T', 2 * T * (e * (c + d) - A))
put('L', 2 * L * (A - e * (c + d)))
put('A', -A**2 + e**2 * Hs)
if not o4:
    put('F', -2 * e * (c + d) * F - 2 * g['b4'] * A * T * L**2 * Hs)
put('c', P)
put('d', V)
put('P', z)
put('V', g['Y'])


def set_n(Y3):
    # E n = E(z/c - P^2/c^2) with E z = Y3
    put('n', Y3 * g['ic'] - z * P * g['ic']**2 - 2 * P * z * g['ic']**2 + 2 * P**3 * g['ic']**3)


set_n(g['Y3'])


def jets(kmax):
    J = {}
    for nm, f in (('c', c), ('d', d)):
        cur = f
        for k in range(kmax + 1):
            J[f'{nm}{k}'] = cur
            cur = E(cur)
    return J


def row(name, J):
    tab = raw_table(name)
    j0 = max(a + j for i, a, j, jm, pm, co in tab)
    i0 = min(i for i, a, j, jm, pm, co in tab if a == 0 and j == j0)
    out = r.zero
    for i, a, j, jm, pm, co in tab:
        h, l = i - i0 + j0 - a - j, j0 - a - j
        if h < 0:
            if (h, a) == (-1, 2) and not o4:
                sc = r.red(-F * g['ib4'] * L**l)          # T^-1 A^2 L^l
            elif (h, a) == (-1, 3) and not o4:
                sc = r.red(-F * g['ib4'] * A * L**l)
            elif o4 and (h, a) in ((-1, 2), (-1, 3)):
                sc = None                                 # profile factor (4 - omF) must kill it
            else:
                raise AssertionError(('negative T power', name, i, a, j, pm))
        else:
            sc = r.red(T**h * L**l * A**a)
        if sc is None:
            val = r.ctx.constant(co)
            for v, ee in pm:
                val = r.red(val * prof[v] ** ee)
            hold = val
            for v, ee in jm:
                for _ in range(ee):
                    hold = r.red(hold * J[v])
            NEG.setdefault(name, r.zero)
            NEG[name] = r.red(NEG[name] + hold * (A**a))
            continue
        val = r.red(co * sc)
        if val == 0:
            continue
        for v, ee in pm:
            val = r.red(val * prof[v] ** ee)
        for v, ee in jm:
            for _ in range(ee):
                val = r.red(val * J[v])
        out += val
    return r.red(out)


NEG = {}
Y0, a0 = solve_linear(r, row('C3', jets(3)), 'Y')
print('C3 pivot on e^2 D^2 d:', a0, flush=True)
put('V', Y0)
Y3, a3 = solve_linear(r, row('W11', jets(3)), 'Y3')
print('W11 pivot on e^3 D^3 c:', a3, flush=True)
set_n(Y3)
J = jets(6)
assert row('C3', J) == 0 and row('W11', J) == 0
if o4:
    print('negative-T parts at omF = 4 (must be zero):', {k: v == 0 for k, v in NEG.items()}, flush=True)
names = ['W31', 'H30', 'W30', 'H41', 'H40', 'H42', 'H43', 'H44', 'H31', 'H32', 'H33']
cols = ['n', 'L', 'A', 'T'] + ([] if o4 else ['F'])
u, S = sp.symbols('u S')
cs, ds = sp.symbols('c d')


def to_sp(f):
    s = sp.Integer(0)
    for ex, cf in f.terms():
        term = sp.Rational(int(cf.p), int(cf.q))
        for nm, k in zip(r.names, ex):
            if k:
                term *= sp.Symbol(nm) ** k
        s += term
    s = s.subs({sp.Symbol('ic'): 1 / cs, sp.Symbol('id'): 1 / ds, sp.Symbol('iP'): 1 / sp.Symbol('P'),
                sp.Symbol('iV'): 1 / sp.Symbol('V'), sp.Symbol('ib4'): 1 / sp.Symbol('b4')})
    # P = u c, V = (S - u) d
    s = s.subs({sp.Symbol('P'): u * cs, sp.Symbol('V'): (S - u) * ds})
    return sp.factor(sp.simplify(s))


M = {}
for k in list(names):
    try:
        f = row(k, J)
    except AssertionError as ex:
        print(k, 'skipped (other Laurent terms, not used):', ex.args[0][1:], flush=True)
        names.remove(k)
        continue
    w0 = r.part(f, 0)
    w1 = r.part(f, 1)
    M[k] = [to_sp(r.coeff(w1, v, 1)) for v in cols]
    print(k, 'weight-0 part zero:', w0 == 0, '| columns', dict(zip(cols, M[k])), flush=True)
use = ['W31', 'H30', 'W30', 'H41'] if not o4 else ['W31', 'W30', 'H41']
cc = ['n', 'L', 'A', 'F'] if not o4 else ['n', 'L', 'A']
if o4:
    print('negative-T parts at omF = 4, zero?:', {k: v == 0 for k, v in NEG.items()}, '(H30 is not used at omF = 4)', flush=True)
Mat = sp.Matrix([[M[k][cols.index(v)] for v in cc] for k in use])
print('T column of all rows zero:', all(M[k][cols.index('T')] == 0 for k in names), flush=True)
print('determinant of', use, 'in', cc, ':', sp.factor(Mat.det()), flush=True)
if not o4:
    # lane's reduced 3 x 3 after eliminating n with W31 (cross-products), columns (L, A, F)
    red = [[sp.factor(M['W31'][0] * M[k][cols.index(v)] - M[k][0] * M['W31'][cols.index(v)]) for v in ('L', 'A', 'F')]
           for k in ('H30', 'W30', 'H41')]
    for k, rr in zip(('H30', 'W30', 'H41'), red):
        print('  after W31 elimination', k, rr, flush=True)
print('time', round(time.time() - t0, 1), 's; complete', flush=True)
