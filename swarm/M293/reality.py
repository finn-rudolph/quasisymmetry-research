"""M293. Non-real g at the ratio -1 divergent-spin place: the order-one reality conditions, symbolically.

Input: the order-one values of place.py in complex mode (out/order1_complex.txt, LocG(2, real=False)), and the
leading-face parametrisation Delta = b02 - b20 = -1/2 - 3g + S b11 (loc2.py / place.py, rho = -1).
Real: the profile constants (b11, c03, c21, c12, d, H, b20), n and W = n I2.  Complex: g = a + i b (b != 0), P.
Both signs S = J = +-i.  Output: the reality of Delta, c30, d, H, b20 solved for b11, c03, Re P, Im P, W.
"""
import re
import sympy as sp

a, b = sp.symbols('a b', real=True)
p1, p2, W, b11, c03, c21, c12 = sp.symbols('p1 p2 W b11 c03 c21 c12', real=True)
txt = open('swarm/M293/out/order1_complex.txt').read()
grab = lambda pat: re.search(pat, txt).group(1).strip()
src = {'c30': grab(r'\nc30 (.*)'), 'd': grab(r'solve Q d (.*)'), 'H': grab(r'solve C H (.*)'), 'b20': grab(r'solve M b20 (.*)')}
for sgn in (1, -1):
    S = sgn*sp.I
    g = a + sp.I*b
    P = p1 + sp.I*p2
    loc = dict(I=S, g=g, P=P, W=W, b11=b11, c03=c03, c21=c21, c12=c12)
    ex = {k: sp.expand(sp.sympify(v.replace('I*', 'SS*'), locals={'SS': S, **{k2: v2 for k2, v2 in loc.items() if k2 != 'I'}}))
          for k, v in src.items()}
    Delta = sp.Rational(-1, 2) - 3*g + S*b11
    sol = {}
    sol[b11] = sp.solve(sp.im(sp.expand(Delta)), b11)[0]
    imc = sp.im(sp.expand(ex['c30'].subs(sol)))
    sol[c03] = sp.solve(imc, c03)[0]
    eqs = [sp.im(sp.expand(ex[k].subs(sol))) for k in ('d', 'H', 'b20')]
    s3 = sp.solve(eqs, [p1, p2, W], dict=True)
    print('S = %si:' % ('+' if sgn > 0 else '-'), 'b11 =', sol[b11], '| c03 =', sp.simplify(sol[c03]), '| solutions:', len(s3))
    for s in s3:
        Pv = sp.simplify((P.subs(s)))
        print('   P =', Pv, '| P - g/(2g+1) =', sp.simplify(Pv - g/(2*g + 1)))
        print('   W =', sp.factor(s[W]))
        for k in ('d', 'H', 'b20'):
            v = sp.simplify(ex[k].subs(sol).subs(s))
            print('   %s =' % k, sp.factor(v), '| imaginary part:', sp.simplify(sp.im(sp.expand(v))))
    # the degenerate branch: is the 3x3 system singular for some b != 0?
    M = sp.Matrix([[sp.diff(e_, v_) for v_ in (p1, p2, W)] for e_ in eqs])
    print('   det of the reality system:', sp.factor(M.det()))
