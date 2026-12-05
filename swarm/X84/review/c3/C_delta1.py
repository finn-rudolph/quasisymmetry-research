"""fork C, own engine: delta = 1, p = 3 (N, M, K) = (1, 2, 3), general profile, from C_face_1_2_3_general.pkl.

(1) face ideal of my own leading coefficients in the scaled residues W = P/(c A) (P = q w, A = q X, so w = c X W)
    and f = F/(V c A) = -w4 X/(V c); expected (W, f + 12) (outer_faces.md).
(2) the three columns (d/dW, d/df of the leading coefficient, next q-coefficient at W = 0, f = -12 = the l column)
    for every row; all 3x3 minors; their common zeros in the profile (expected 16 o = 67, 32 k = 5, k = c K0/(4-o)).
(3) the lane's angular polynomials at the face, compared with mine (ratio free of W, f, profiles).
Only (3) imports lane code."""
import pickle
import sys
from itertools import combinations
from pathlib import Path
import sympy as s
HERE = Path(__file__).resolve().parent
PK = sys.argv[1] if len(sys.argv) > 1 else 'C_face_1_2_3_general.pkl'
dat = pickle.load(open(HERE / PK, 'rb'))
print('input', PK, flush=True)
names = dat['names']
loc = {n: s.Symbol(n) for n in names}
for u in ['c', 'd', 'V', 'X', 'w4', 'S1', 'S2']:
    loc['i' + u] = 1 / s.Symbol(u)
c, d, V, X, w4, w = (loc[n] for n in ('c', 'd', 'V', 'X', 'w4', 'w'))
W, f = s.symbols('W f')
prof = [loc[n] for n in names if n in ('b', 'hF', 'hFF', 'hFFF', 'hFFFF', 'omG', 'lFF', 'lFG', 'lGG', 'mFFF', 'mFFG', 'mFGG', 'mGGG')]


def P(sv):
    return s.sympify(sv.replace('^', '**'), locals=loc)


Xf = -f * V * c / w4
lead, nxt = {}, {}
for k, (first, ls, ns) in dat['rows'].items():
    L0 = s.factor(P(ls).subs(w, c * X * W).subs(X, Xf))
    lead[k] = L0
    nxt[k] = P(ns).subs(w, 0).subs(X, 12 * V * c / w4)
    # strip unit monomial factors
    num = s.factor(s.numer(s.together(L0)))
    core = s.Mul(*[fa**e for fa, e in s.factor_list(num)[1] if fa.free_symbols & {W, f}])
    print(k, 'order', first, 'core', core, '| other symbols', sorted(map(str, core.free_symbols - {W, f})), flush=True)
    lead[k] = (L0, core)
cores = [v[1] for v in lead.values()]
gb = s.groebner(cores, W, f, order='lex')
print('(1) face ideal of own leading coefficients over Q:', list(gb.exprs), flush=True)
# (2) columns at W = 0, f = -12
pt = {W: 0, f: -12}
rows = []
for k, (L0, core) in lead.items():
    cW = s.together(s.diff(L0, W).subs(pt))
    cf = s.together(s.diff(L0, f).subs(pt))
    assert s.simplify(L0.subs(pt)) == 0, k
    cl = s.together(nxt[k])
    rows.append((k, cW, cf, cl))
    print(k, 'columns', s.factor(cW), '|', s.factor(cf), '|', s.factor(cl), flush=True)
mins = []
for (a1, b1, c1, d1), (a2, b2, c2, d2), (a3, b3, c3, d3) in combinations(rows, 3):
    m = s.Matrix([[b1, c1, d1], [b2, c2, d2], [b3, c3, d3]]).det()
    m = s.factor(s.numer(s.together(m)))
    if m != 0:
        mins.append(m)
print('nonzero 3x3 minors', len(mins), 'of', len(list(combinations(rows, 3))), flush=True)
K0 = s.Symbol('K0')
lFG, omG = loc['lFG'], loc['omG']
# express through K0 = 2 lFG + (4 + w4) omG
red = []
for m in mins:
    mm = s.expand(m.subs(lFG, (K0 - (4 + w4) * omG) / 2))
    core = s.Mul(*[fa**e for fa, e in s.factor_list(mm)[1] if fa.free_symbols & {K0, w4} and not (fa.is_Symbol)])
    red.append(core)
print('symbols in minors after K0:', sorted(map(str, set().union(*[r.free_symbols for r in red]))), flush=True)
print('distinct minor cores:', sorted(set(map(str, red)))[:12], flush=True)
gbm = s.groebner(red, K0, w4, order='lex', domain=s.QQ.frac_field(c, d, V))
print('(2) common zeros of the minors in (K0, w4) over Q(c, d, V):', [s.factor(g) for g in gbm.exprs], flush=True)
print('    expected: 16 o = 67 i.e. w4 = 3/16, and 32 k = 5 with k = c K0/(4 - o) = -c K0/w4', flush=True)
# (3) lane comparison
sys.path.insert(0, str(HERE.parents[1]))
from angular_system import angular, w as lw, a as la, l as ll, f as lf, j as lj, o as lo, K as lK
ang = angular('review', 5, 2)
pairs = {'H30': 'H', 'W30': 'W', 'H41': 'B', 'H42': 'B2', 'H40': 'J', 'Tz': 'Z'}
for mine, lane in pairs.items():
    lp = ang[lane].subs({la: 1, ll: 0, lj: 0}).subs({lw: W, lf: f, lo: 4 + w4})
    r = s.factor(s.together(lead[mine][0] / lp))
    print('(3)', mine, '/', lane, '=', r, '| free of W, f:', not (r.free_symbols & {W, f}), flush=True)
print('complete', flush=True)
