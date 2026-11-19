"""M44 corner: the explicit order-3 family g'^2 = c g^4 + d, y = (27/20) g g', P1 = 31c/5, mu = d/2, kappa = 3d/20
(found by hand) tested on the order-5 relation Rt (gy.pkl)."""
import sympy as sp, pickle
d_ = pickle.load(open('gy.pkl', 'rb'))
Rt = sp.sympify(d_['Rt']); G3 = sp.sympify(d_['G3']); Y1 = sp.sympify(d_['Y1'])
sy = {str(x): x for x in Rt.free_symbols | G3.free_symbols | Y1.free_symbols}
g, g1, g2, y = sy['g'], sy['g1'], sy['g2'], sy['y']
a2, c2, P2, P1, mu, kap = sy['a2'], sy['c2'], sy['P2'], sy['P1'], sy['mu'], sy['kappa']
c, d, h, s = sp.symbols('c d h s')
par = {P1: sp.Rational(31, 5) * c, mu: d / 2, kap: sp.Rational(3, 20) * d}
pt = {g: s, g1: h, g2: 2 * c * s ** 3, y: sp.Rational(27, 20) * s * h}
# flow check: g2' = G3 and y' = Y1 on the family (h^2 = c s^4 + d)
chk1 = sp.expand((G3.subs(par).subs(pt) - 6 * c * s ** 2 * h))
chk1 = sp.expand(chk1.subs(h ** 3, h * (c * s ** 4 + d)))
chk2 = sp.expand(Y1.subs(par).subs(pt) - sp.Rational(27, 20) * (h ** 2 + s * 2 * c * s ** 3)).subs(h ** 2, c * s ** 4 + d)
print('flow checks (must be 0):', sp.simplify(chk1), sp.expand(chk2))
R = sp.expand(Rt.subs(par).subs(pt))
P = sp.Poly(R, h)
assert all(m[0] % 2 == 0 for m in P.monoms())
R = sp.expand(sum(co * (c * s ** 4 + d) ** (m[0] // 2) for m, co in zip(P.monoms(), P.coeffs())))
cf = sp.Poly(R, s).all_coeffs()
print('Rt on the family: polynomial in s of degree', sp.Poly(R, s).degree(), 'with', len([x for x in cf if x != 0]), 'non-zero coefficients')
for x in cf:
    if x != 0:
        print('   ', sp.factor(x))
sol = sp.solve([x for x in cf if x != 0], [a2, c2, P2, c, d], dict=True)
print('solutions in (a2, c2, P2, c, d):', sol)
