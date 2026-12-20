"""M293. Structure of the leftover equations with symbolic g (out/sym_real_6.json): B5, B6 against M3, M4."""
import json, sys
import sympy as sp
d = json.load(open(sys.argv[1]))
vs = d['variables']
syms = sp.symbols(vs)
loc = dict(zip(vs, syms))
E = {k: sp.sympify(d['eqs'][k].replace('^', '**'), locals=loc) for k in ('M3', 'M4', 'B5', 'B6')}
H = sp.sympify(d['H'].replace('^', '**'), locals=loc)
R, W, nu, g, P, A = (loc[v] for v in ('vR', 'vW', 'vnu', 'vg', 'vP', 'vA'))
def lcR(f):
    return sp.Poly(f, R).LC()
c5 = sp.cancel(lcR(E['B5'])/lcR(E['M3']))
D5 = sp.factor(sp.expand(E['B5'] - c5*E['M3']))
print('B5 - (%s) M3 =' % c5, D5)
c6 = sp.cancel(lcR(E['B6'])/lcR(E['M4']))
D6 = sp.factor(sp.expand(E['B6'] - c6*E['M4']))
print('B6 - (%s) M4 =' % c6, str(D6)[:3000])
print('H =', sp.factor(H))
json.dump(dict(D5=str(D5), D6=str(D6), c5=str(c5), c6=str(c6)), open(sys.argv[1].replace('.json', '_struct.json'), 'w'))
