"""Exact enclosures for the planar example in result.md, using SymPy over QQ."""
from math import comb
from sympy import Poly, Rational as Q, symbols

x = symbols("x")
one = Poly(1, x, domain="QQ")
X = Poly(x, x, domain="QQ")
cos2 = 2*X**2 - one
cos3 = 4*X**3 - 3*X
rho = one + cos2/4 + cos3/8
support = one - cos2/12 - cos3/64


def angular_mean(poly):
    """Mean of poly(cos(theta)) in the uniform angular measure."""
    return sum(c * Q(comb(k, k//2), 2**k)
               for (k,), c in poly.terms() if k % 2 == 0)


def second(poly):
    return (one - X**2)*poly.diff().diff() - X*poly.diff()


def gradient_product(a, b):
    return (one - X**2)*a.diff()*b.diff()


def moment_numerator(z):
    # This polynomial over rho**7 gives the A moment after two integrations by parts.
    speed_sq = gradient_product(rho, rho)
    factor = (rho**2 * second(z) - 3*rho*gradient_product(z, rho)
              - 2*rho*z*second(rho) + 4*z*speed_sq)
    return 2*(speed_sq + rho**2/4)*factor


# 1 - eta <= rho * inv <= 1 on [-1, 1], by an exact polynomial identity.
order = 32
eta = Q(3, 8)**order
inv = (one - (one-rho)**order).exquo(rho)
inv_powers = {1: inv, 7: inv**7}


def enclose(numerator, power, low, high):
    mid = angular_mean(numerator*inv_powers[power])
    sup_bound = sum(abs(c) for c in numerator.all_coeffs())
    error = sup_bound * power * eta * Q(8, 5)**power
    assert Q(low) < mid-error <= mid+error < Q(high)
    return (Q(low), Q(high))


def row(z, bounds):
    m0 = enclose(z, 1, *bounds[0])
    m1 = angular_mean(z*rho**3)
    assert Q(bounds[1][0]) < m1 < Q(bounds[1][1])
    ma = enclose(moment_numerator(z), 7, *bounds[2])
    return m0, (m1, m1), ma


def subtract_product(a, b, c, d):
    first = [i*j for i in a for j in b]
    second_ = [i*j for i in c for j in d]
    return min(first)-max(second_), max(first)-min(second_)


row_x = row(X, ((".014", ".015"), (".049", ".051"), ("-.582", "-.580")))
row_s = row(support, (("1.054", "1.055"), ("1.082", "1.083"), ("-.630", "-.627")))
den = subtract_product(row_x[0], row_s[2], row_x[2], row_s[0])
num = subtract_product(row_x[1], row_s[2], row_x[2], row_s[1])
assert den[0] > 0 and num[0] > Q(9, 10)*den[1]
# The odd moment is -2 times the angular mean of cos(theta)*rho**2.
odd = -2*angular_mean(X*rho**2)
mean_y_sq = angular_mean(rho**5)/angular_mean(rho)
assert odd != 0 and mean_y_sq < Q(3, 2)
print("Moment matrix invertible. c0 > 9/10. Mean of y^2 =", mean_y_sq)
print("Odd moment in normalized angular integrals =", odd)
