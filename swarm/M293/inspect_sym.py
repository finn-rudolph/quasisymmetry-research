import json, sys
import sympy as sp
d = json.load(open(sys.argv[1]))
vs = d['variables']
syms = sp.symbols(vs)
loc = dict(zip(vs, syms))
print('variables', vs, 'inverted', d['inverted'], 'solved', d['solved'])
print('H =', sp.factor(sp.sympify(d['H'].replace('^', '**'), locals=loc)))
print('lam =', sp.factor(sp.sympify(d['lam'].replace('^', '**'), locals=loc)))
for k, s in d['eqs'].items():
    if len(s) > 60000:
        print(k, 'long', len(s)); continue
    f = sp.Poly(sp.sympify(s.replace('^', '**'), locals=loc), *syms)
    print(k, 'terms', len(f.terms()), 'degrees', dict(zip(vs, f.degree_list())))
    if k in ('B5', 'M3'):
        for v in ('vR', 'vW', 'vnu'):
            if v in vs:
                lc = sp.factor(sp.Poly(f.as_expr(), loc[v]).LC())
                print('   leading coefficient in', v, ':', str(lc)[:300])
