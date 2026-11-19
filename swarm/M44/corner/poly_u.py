"""M44 corner: solutions of the order-3 system with g'^2 = u(g) a polynomial (elliptic / elementary profiles).
Order 3 in the variable s = g:  u = g'^2, Y = y/g':
    (II') u_s Y = -s^2 u_ss/2 - u + 2 P1 s^4 + 2 mu
    (I')  u Y_s + u_s Y/2 = s u_s/4 + 3u/2 + P1 s^4/4 - kappa
Eliminating Y:  u (N' u_s - N u_ss) + N u_s^2/2 = u_s^2 (s u_s/4 + 3u/2 + P1 s^4/4 - kappa),  N := RHS of (II').
Then the order-5 relation Rt (gy.pkl) on such a solution: g1^2 = u, g2 = u_s/2, g1 y = u Y, y^2 = u Y^2."""
import sympy as sp, pickle, sys
s = sp.Symbol('s')
P1, mu, kap = sp.symbols('P1 mu kappa')
deg = int(sys.argv[1]) if len(sys.argv) > 1 else 4
cs = sp.symbols(f'c0:{deg + 1}')
u = sum(c * s ** k for k, c in enumerate(cs))
us, uss = sp.diff(u, s), sp.diff(u, s, 2)
N = -s ** 2 * uss / 2 - u + 2 * P1 * s ** 4 + 2 * mu
eq = sp.expand(u * (sp.diff(N, s) * us - N * uss) + N * us ** 2 / 2 - us ** 2 * (s * us / 4 + sp.Rational(3, 2) * u + P1 * s ** 4 / 4 - kap))
coeffs = sp.Poly(eq, s).all_coeffs()
print('degree of u:', deg, '; equations:', len(coeffs))
sols = sp.solve(coeffs, list(cs) + [P1, mu, kap], dict=True)
d = pickle.load(open('gy.pkl', 'rb'))
Rt = sp.sympify(d['Rt'])
sy = {str(x): x for x in Rt.free_symbols}
g, g1, g2, y = sy['g'], sy['g1'], sy['g2'], sy['y']
a2, c2, P2 = sy['a2'], sy['c2'], sy['P2']
for sol in sols:
    uu = sp.expand(u.subs(sol))
    if sp.diff(uu, s) == 0:
        continue
    print('solution: u =', sp.factor(uu), '| P1 =', sol.get(P1, P1), 'mu =', sol.get(mu, mu), 'kappa =', sol.get(kap, kap))
    usol = sp.diff(uu, s)
    Nsol = N.subs(sol).doit()
    Nsol = (-s ** 2 * sp.diff(uu, s, 2) / 2 - uu + 2 * sol.get(P1, P1) * s ** 4 + 2 * sol.get(mu, mu))
    Ysol = sp.cancel(Nsol / usol)
    # Rt is even under (g1, y) -> (-g1, -y): substitute g1 = h, y = h Y, h^2 = u
    h = sp.Symbol('h')
    Rs = sp.expand(Rt.subs({sy['P1']: sol.get(P1, P1), sy['mu']: sol.get(mu, mu), sy['kappa']: sol.get(kap, kap)}).subs({g: s, g1: h, y: h * Ysol, g2: usol / 2}))
    Rs = sp.cancel(sp.expand(Rs).subs(h ** 2, uu))
    # replace even powers of h
    Rp = sp.Poly(sp.together(Rs).as_numer_denom()[0], h)
    assert all(m[0] % 2 == 0 for m in Rp.monoms()), 'odd power of h'
    num = sp.expand(sum(c * uu ** (m[0] // 2) for m, c in zip(Rp.monoms(), Rp.coeffs())))
    cf = sp.Poly(num, s).all_coeffs()
    free = sorted(set().union(*[c.free_symbols for c in cf]), key=str)
    print('   order 5: numerator of Rt in s has degree', sp.Poly(num, s).degree(), '; unknowns', free)
    sol5 = sp.solve(cf, free, dict=True)
    print('   order-5 solutions:', sol5 if sol5 else 'NONE')
