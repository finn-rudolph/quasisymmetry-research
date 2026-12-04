"""M141: the vacuum slice (I2 = pp = I4 = 0) of the helical-axis family: compare with P* (M132).
On the family R0 gives T0 = -37 nu/(14 k0^2) at I2 = 0, so tau = T + I2 - nu/kappa^2 = -(51/14) nu/k0^2 (P*: torsion
(51/14) gam). Then R3 and I4 = 0 are two equations in (k0, nu)."""
import sys
from pathlib import Path
import sympy as sp
HERE = Path(__file__).resolve().parent
sys.argv = sys.argv[:1]
exec(open(HERE / 'helical_solve.py').read().split("print('lam-system")[0])
sub = {I2: 0, pp: 0, T0: -sp.Rational(37, 14) * nu / k0**2}
R3 = (-36 * I2**2 * k0**4 - 30 * I2 * T0 * k0**4 + 171 * I2 * k0**2 * nu + 78 * T0**2 * k0**4 + 52 * T0 * k0**2 * nu
      + 7 * k0**6 - 25 * k0**4 * nu**2 - 227 * nu**2)
r3 = sp.factor(sp.together(R3.subs(sub)))
print('R3 on the vacuum slice:', r3)
idx = (1, 2, 4, 5)
A4 = A.extract(list(idx), [0, 1, 2, 3]).subs(sub)
b4 = b.extract(list(idx), [0]).subs(sub)
A4c = A4.copy()
A4c[:, 3] = -b4
num = sp.factor(sp.together(A4c.det(method='berkowitz')))
den = sp.factor(sp.together(A4.det(method='berkowitz')))
print('I4 numerator factors:', [f for f, e in sp.factor_list(sp.numer(num))[1]])
print('I4 denominator factors:', [f for f, e in sp.factor_list(sp.numer(den))[1]])
a, n = sp.symbols('a n')
f1 = 686 * a**3 - 2450 * a**2 * n + 17677 * n
f2 = 230496 * a**6 - 197568 * a**5 * n - 2230872 * a**4 * n**2 + 10577924 * a**3 * n - 13478374 * a**2 * n**2 + 40465759 * n**2
res = sp.factor(sp.resultant(f1, f2, n))
print('resultant in a = k0^2:', res)
for fac, e in sp.factor_list(res)[1]:
    if sp.degree(fac, a) >= 1:
        print('  factor', fac, ' discriminant', sp.factorint(sp.discriminant(fac, a)) if sp.degree(fac, a) <= 4 else '')
