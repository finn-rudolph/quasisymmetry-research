"""fork C: own triple-tie ideal at (p, m) = (2, 1), general profile (o != 4), following the lane's elimination order:
my H30 leading coefficient is solved for K (= c K0/(4-o)) and substituted; then a Groebner basis over Q in
(W, a, j, f) with a j f (and the K pivot) inverted.  Rows: all my leading coefficients except DdH40 (H40 Laurent term,
extra profiles), i.e. H30, W30, H41, H42, H40, Tz, their E-derivatives, E^2 H30, E(d H41), E(d H42), E(Tz/d)."""
import sys
from pathlib import Path
import sympy as s
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[3]))
import pickle
from qslib import singular as sg
W, a, j, f, K = s.symbols('W a j f K')
dat = pickle.load(open(HERE / 'C_face_1_1_2_general.pkl', 'rb'))
loc = {n: s.Symbol(n) for n in dat['names']}
for u in ['c', 'd', 'V', 'X', 'w4', 'S1', 'S2']:
    loc['i' + u] = 1 / s.Symbol(u)
c = loc['c']
subs = [('w', W), ('X', a / c), ('V', j / c**2), ('lFG', (s.Symbol('K0') - (4 + loc['w4']) * loc['omG']) / 2),
        ('K0', -K * loc['w4'] / c), ('w4', -j * f / a**2)]
cores = {}
for k, (first, ls, ns) in dat['rows'].items():
    if k == 'DdH40':
        continue
    e = s.sympify(ls.replace('^', '**'), locals=loc)
    for var, val in subs:
        e = e.subs(loc.get(var, s.Symbol(var)), val)
    num = s.numer(s.factor(s.together(e)))
    core = s.Mul(*[fa**m for fa, m in s.factor_list(num)[1] if not fa.is_Symbol])
    assert not (core.free_symbols - {W, a, j, f, K}), (k, core.free_symbols)
    cores[k] = s.expand(core)
h = cores['H30']
h1, h0 = s.Poly(h, K).coeff_monomial(K), s.Poly(h, K).coeff_monomial(1)
assert s.Poly(h, K).degree() == 1
print('H30 K pivot', s.factor(h1), flush=True)
Ksol = -h0 / h1
pol = []
for k, v in cores.items():
    if k == 'H30':
        continue
    e = s.numer(s.together(v.subs(K, Ksol)))
    e = s.Poly(e, W, a, j, f).clear_denoms()[1].primitive()[1].as_expr()
    if e != 0:
        pol.append(e)
zz = s.Symbol('zz')
pol.append(s.expand(a * j * f * h1 * zz - 1))
names = ['W', 'a', 'j', 'f', 'zz']
body = [sg.ring(0, names), sg.ideal(pol, names), 'option(redSB); ideal G=std(I);', sg.emit('basis', 'G'),
        sg.emit('dim', 'dim(G)')]
ret = sg.run('\n'.join(body), timeout=1500, max_rss_gb=0.8)
if not ret.ok:
    print('unfinished', ret.reason, flush=True)
    raise SystemExit(3)
print('own triple ideal over Q (K solved from H30, a j f inverted): dim', ret.values['dim'], 'basis',
      ret.values['basis'][:400], flush=True)
print('complete', flush=True)
