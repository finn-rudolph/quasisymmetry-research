"""fork C: own derivative rows vs the lane's angular derivative rows at the triple tie (p, m) = (2, 1), general profile.
The actual derivation E of the fixed chart differs from the lane's frozen D_e by Euler/normalization multiples of the
row (proportional to lam ~ -2 q X, i.e. to a in scaled units).  Test: my_D / u lies in the Q-span of
{lane D-row, a * lane row} (and for DDH: {DDH, a DH, a^2 H, a H}), for the unit monomial u found from the data.
Weighted homogeneity makes the l = 1 polynomials the full angular polynomials."""
import pickle
import sys
from pathlib import Path
import sympy as s
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from angular_system import angular, w as lw, a as la, l as ll, f as lf, j as lj, o as lo, K as lK

W, a, j, f, K = s.symbols('W a j f K')
dat = pickle.load(open(HERE / 'C_face_1_1_2_general.pkl', 'rb'))
loc = {n: s.Symbol(n) for n in dat['names']}
for u in ['c', 'd', 'V', 'X', 'w4', 'S1', 'S2']:
    loc['i' + u] = 1 / s.Symbol(u)
c, d = loc['c'], loc['d']
subs = [('w', W), ('X', a / c), ('V', j / c**2), ('lFG', (s.Symbol('K0') - (4 + loc['w4']) * loc['omG']) / 2),
        ('K0', -K * loc['w4'] / c), ('w4', -j * f / a**2)]
mine = {}
for k, (first, ls, ns) in dat['rows'].items():
    e = s.sympify(ls.replace('^', '**'), locals=loc)
    for var, val in subs:
        e = e.subs(loc.get(var, s.Symbol(var)), val)
    mine[k] = s.together(e)
ang = angular('review', 5, 2)
lane = {k: s.expand(v.subs(ll, 1).subs({lw: W, la: a, lj: j, lf: f, lK: K}, simultaneous=True)
                    .subs(lo, 4 - j * f / a**2)) for k, v in ang.items()}
tests = [('DW30', 'DW', ['DW', ('a', 'W')]), ('DdH41', 'DB', ['DB', ('a', 'B')]), ('DdH42', 'DB2', ['DB2', ('a', 'B2')]),
         ('DiTz', 'DZ', ['DZ', ('a', 'Z')]), ('DH30', 'DH', ['DH', ('a', 'H')]),
         ('DDH30', 'DDH', ['DDH', ('a', 'DH'), ('a2', 'H'), ('a', 'H')])]
mons = [c**i * d**k * j**m for i in range(-9, 10) for k in (-1, 0, 1) for m in range(-3, 4)]
for my, ln, basis in tests:
    B = []
    for b in basis:
        if isinstance(b, str):
            B.append(lane[b])
        else:
            B.append(s.expand({'a': a, 'a2': a**2}[b[0]] * lane[b[1]]))
    found = None
    num = s.numer(s.factor(mine[my]))
    den = s.denom(s.factor(mine[my]))
    for u in mons:
        tgt = s.cancel(num * u / den)
        if tgt.free_symbols & {c, d}:
            continue
        coeffs = s.symbols(f'k0:{len(B)}')
        eq = s.Poly(s.numer(s.together(tgt - sum(k_ * b_ for k_, b_ in zip(coeffs, B)))), W, a, j, f, K).coeffs()
        sol = s.solve(eq, coeffs, dict=True)
        if sol:
            found = (u, sol[0])
            break
    print(my, 'vs lane', ln, ':', 'in span' if found else 'NOT in span', found, flush=True)
print('complete', flush=True)
