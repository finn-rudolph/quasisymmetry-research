"""X85 brief, first test, step 4b: at the face a = 0 the level-3 constants b20, b02, pp enter K2, R1_P4, R2_P6 only
through beta = 4 b20 - 2 b02 + pp (check: substitute b20 = (beta - pp + 2 b02)/4 and look for b02, pp). Also b11?"""
import sympy as sp

src = open('swarm/X85/brief/cc_face0.py').read()
exec(src.split('# generic count')[0])
beta = sp.Symbol('beta')
for nm, ex in (('K2', K2), ('R1_P4', A4), ('R2_P6', A6)):
    e2 = sp.expand(ex.subs(syms['b20'], (beta - syms['pp'] + 2 * syms['b02']) / 4))
    left = sorted(str(s) for s in e2.free_symbols if str(s) in CON or str(s) == 'beta')
    print('(vi-b) %s after b20 -> (beta - pp + 2 b02)/4: symbols among constants %s' % (nm, left))
