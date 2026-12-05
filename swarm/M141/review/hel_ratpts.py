"""M141 referee: rational points of the helical family {R0 = R3 = 0} (lane result.md, main finding 2).
I2 from R0; R3 is then a quadratic in T0; search small rational (k0, nu) with a square discriminant."""
from fractions import Fraction as Fr
from math import isqrt
import itertools


def sq(fr):
    if fr < 0:
        return None
    a, b = fr.numerator, fr.denominator
    ra, rb = isqrt(a), isqrt(b)
    return Fr(ra, rb) if ra * ra == a and rb * rb == b else None


def R3(k0, T0, nu, I2):
    return (-36 * I2**2 * k0**4 - 30 * I2 * T0 * k0**4 + 171 * I2 * k0**2 * nu + 78 * T0**2 * k0**4
            + 52 * T0 * k0**2 * nu + 7 * k0**6 - 25 * k0**4 * nu**2 - 227 * nu**2)


out = []
vals = sorted({Fr(a, b) for a in range(-12, 13) for b in range(1, 9) if a})
for k0 in [v for v in vals if v > 0]:
    for nu in vals:
        # R3(T0) = a T0^2 + b T0 + c with I2 = (14 T0 k0^2 + 37 nu)/(13 k0^2)
        f = lambda T: R3(k0, T, nu, (14 * T * k0**2 + 37 * nu) / (13 * k0**2))
        c = f(Fr(0)); s1 = f(Fr(1)); m1 = f(Fr(-1))
        a = (s1 + m1) / 2 - c
        b = (s1 - m1) / 2
        if a == 0:
            continue
        r = sq(b * b - 4 * a * c)
        if r is None:
            continue
        for T0 in ((-b + r) / (2 * a), (-b - r) / (2 * a)):
            I2 = (14 * T0 * k0**2 + 37 * nu) / (13 * k0**2)
            C = nu**2 - nu**2 / k0**4 + 2 * T0 * nu / k0**2
            assert R3(k0, T0, nu, I2) == 0
            if T0 != 0 and C != 0:
                out.append((k0, nu, T0, I2, C))
print(len(out), 'rational family points (k0, nu, T0, I2, C) with T0 C != 0; the first 10:')
for o in sorted(out, key=lambda t: sum(abs(x.numerator) + x.denominator for x in t))[:10]:
    print('  ', [str(x) for x in o])
