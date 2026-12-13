"""Checks for result.md s3.3 (Theorem R) and the Remark of s3.2.

(1) For a sample rational Z, the conformal factor a = 4|zeta_w|^2/(1+|zeta|^2)^2 with
    zeta = Z(exp(c0 (u + i chi))) equals the rational expression in t = exp(i c0 chi) of step (alpha),
    at sample real points (50 digits).
(2) That expression satisfies the Liouville equation Laplace(log a) = -2 a identically in (u, chi)
    (exact symbolic derivatives, evaluated at sample points with 50 digits; also at complex chi).
(3) Polynomial identity: a = P(chi+u) + P(chi-u) with P'^2 = -2 P^3 + 2 c2 P + c3 (so P'' = -3 P^2 + c2)
    gives a Lap a - |grad a|^2 + 2 a^3 = -4 c3; so it solves the Liouville equation exactly when c3 = 0.
"""
import sympy as sp

u, chi = sp.symbols('u chi', real=True)
c0 = sp.Rational(3, 2)
z, t, rho = sp.symbols('z t rho')

Zf = (z**2 + (1 + 2*sp.I)*z + 3) / (2*z - sp.I)            # sample rational Z
Zs = (z**2 + (1 - 2*sp.I)*z + 3) / (2*z + sp.I)            # conjugated coefficients
dZ = sp.diff(Zf, z)
dZs = sp.diff(Zs, z)

# (alpha): expression in t for real u
a_alpha = 4*c0**2*rho**2*dZ.subs(z, rho*t)*dZs.subs(z, rho/t) / (1 + Zf.subs(z, rho*t)*Zs.subs(z, rho/t))**2

ok = True
pts = [(sp.Rational(1, 7), sp.Rational(2, 5)), (sp.Rational(-3, 11), sp.Rational(13, 9)), (sp.Rational(5, 13), sp.Rational(-7, 3))]
print('(1) a from the definition against the expression in t')
for (uu, cc) in pts:
    zz = sp.exp(c0*(uu + sp.I*cc))
    zeta = Zf.subs(z, zz)
    zeta_w = c0*zz*dZ.subs(z, zz)
    a_def = 4*sp.Abs(zeta_w)**2/(1 + sp.Abs(zeta)**2)**2
    a_t = a_alpha.subs({rho: sp.exp(c0*uu), t: sp.exp(sp.I*c0*cc)})
    d = sp.N(a_def - a_t, 50)
    print('   u=%s chi=%s  a=%s  difference=%s' % (uu, cc, sp.N(a_def, 15), sp.N(abs(d), 5)))
    ok = ok and abs(d) < sp.Float(10)**(-40)

print('(2) Liouville equation for the expression in t (chi real and complex)')
U, X = sp.symbols('U X')
a_ux = a_alpha.subs({rho: sp.exp(c0*U), t: sp.exp(sp.I*c0*X)})
L = sp.log(a_ux)
lap = sp.diff(L, U, 2) + sp.diff(L, X, 2) + 2*a_ux
for (uu, cc) in pts + [(sp.Rational(1, 7), sp.Rational(2, 5) + sp.I*sp.Rational(1, 3)), (sp.Rational(2, 9), -1 + sp.I*sp.Rational(3, 4))]:
    val = sp.N(lap.subs({U: uu, X: cc}), 50)
    ref = sp.N(a_ux.subs({U: uu, X: cc}), 50)
    print('   u=%s chi=%s  |Lap log a + 2a| / |a| = %s' % (uu, cc, sp.N(abs(val)/abs(ref), 5)))
    ok = ok and abs(val)/abs(ref) < sp.Float(10)**(-40)

print('(3) special solution a = P(chi+u) + P(chi-u)')
p, q, c2, c3 = sp.symbols('p q c2 c3')
P1sq = lambda x: -2*x**3 + 2*c2*x + c3       # P'^2
P2 = lambda x: -3*x**2 + c2                  # P''
a = p + q
lap_a = 2*(P2(p) + P2(q))                    # a_uu + a_chichi
grad2 = 2*(P1sq(p) + P1sq(q))                # a_u^2 + a_chi^2 (cross terms cancel)
expr = sp.expand(a*lap_a - grad2 + 2*a**3)
print('   a Lap a - |grad a|^2 + 2 a^3 =', expr)
ok = ok and sp.simplify(expr + 4*c3) == 0

print('ALL PASS' if ok else 'FAIL')
