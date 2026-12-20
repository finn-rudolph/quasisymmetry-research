"""M290 (B1): leading small-r coefficient of the first-order response g_{m,k}(r) of a CK mode on the Lundquist field.

G^(i) = 2 B0(B0.B_i) + B_i(F0) = g(r) sin(chi) for psi = J_m(gamma r) cos(chi), lam = 1, gamma^2 = 1 - k^2:
  g = -2 nu A + (2 J1(r)^2 / r) (m J_m/r + k d_r J_m(gamma r)),  nu = m J1(r)/r + k J0(r),
  A = -J1(r) (d_r J_m(gamma r) + m k J_m/r) + gamma^2 J0(r) J_m(gamma r).
Claim (result.md, B1): g = c r^m (1+k) [2k^2 + 2(m-1)k + m(m-1)/2] + O(r^(m+2)), c = (gamma/2)^m/m!,
so g == 0 only for (m,k) = (1,0) (translation mode) [and the degenerate gamma = 0 limits].
Also: g_{1,0} == 0 identically (exact, J1' = J0 - J1/r).
"""
import sympy as sp

r, k = sp.symbols('r k')
for m in range(0, 6):
    g2 = 1 - k ** 2
    gam = sp.sqrt(g2)
    N = m + 4
    # series of J_m(gamma r) and J0, J1 in r (exact, from the power series)
    def Jser(n, x, terms=6):
        return sum((-1) ** j * (x / 2) ** (2 * j + n) / (sp.factorial(j) * sp.factorial(j + n)) for j in range(terms))
    Jm = Jser(m, gam * r)
    J0 = Jser(0, r)
    J1 = Jser(1, r)
    dJm = sp.diff(Jm, r)
    nu = m * J1 / r + k * J0
    A = -J1 * (dJm + m * k * Jm / r) + g2 * J0 * Jm
    g = -2 * nu * A + (2 * J1 ** 2 / r) * (m * Jm / r + k * dJm)
    ser = sp.series(sp.expand(g), r, 0, m + 2).removeO()
    lead = sp.simplify(sp.expand(ser).coeff(r, m))
    c = (gam / 2) ** m / sp.factorial(m)
    claim = c * (1 + k) * (2 * k ** 2 + 2 * (m - 1) * k + sp.Rational(m * (m - 1), 2))
    print('m=%d: leading coeff of r^%d = %s ; claim - lead = %s ; lower orders zero: %s' % (
        m, m, sp.factor(lead), sp.simplify(lead - claim),
        all(sp.simplify(sp.expand(ser).coeff(r, j)) == 0 for j in range(0, m))))
# exact: (m,k) = (1,0)
x = sp.Symbol('x', positive=True)
J0, J1 = sp.besselj(0, x), sp.besselj(1, x)
Jm, dJm = J1, sp.diff(J1, x)
nu = J1 / x
A = -J1 * dJm + J0 * J1
g = -2 * nu * A + (2 * J1 ** 2 / x) * (J1 / x)
print('(m,k)=(1,0): g simplifies to', sp.simplify(g.rewrite(sp.besselj)))
for xv in ['0.3', '1.7', '4.2']:
    print('   g(%s) = %s' % (xv, sp.N(g.subs(x, sp.Rational(xv)), 30)))
