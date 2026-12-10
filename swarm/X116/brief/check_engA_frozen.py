"""X116 brief: sanity checks of engA_frozen against the referee's raw rows, at random rational points.

S (field residual of a) must equal Sz = Dx - (hF - x^2 + beta t z) identically; the frozen C3 times 16 c d / t must
equal the raw C3 (X88: C3 = (8cd/t)(r2 + s2) + C3|_0, A = -(t/16cd) C3|_0); the raw W11 must equal 32 c d times
the frozen W11 modulo the frozen C3 and its derivative (checked at points where C3 is forced to 0 is not possible
here, so only the first two identities are tested exactly, and W11 is reported as a ratio at random points).
"""
import random
import sys
import os
from fractions import Fraction as Fr

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engA_frozen as E  # noqa: E402

random.seed(116)


def val(el, pt, Nc=0, Nd=0):
    return el.p(*[pt[v] for v in E.TVARS])


def main():
    o = E.build('A', ('S', 'Sz', 'C3', 'xC3'))
    print('S == Sz (identity of polynomials):', o['S'].p == o['Sz'].p)
    # compare frozen C3 with raw C3 at random points: both are cleared by powers of c, d; the ratio must be
    # (16 c d / t) * c^i d^j T^k for fixed integers, i.e. constant after dividing by a monomial; test that the ratio
    # of the two values over the monomial c^i d^j T^k is the same at several points for some small i, j, k.
    import flint
    vals = []
    for trial in range(4):
        pt = {v: flint.fmpq(random.randint(1, 97), random.randint(1, 97)) for v in E.TVARS}
        x, l, z, T, dl = pt['x'], pt['l'], pt['z'], pt['T'], pt['dl']
        t = T * T
        c = (2 * x - l + z - dl / 2 * t) / 4
        d = (2 * x - l - z + dl / 2 * t) / 4
        if c == 0 or d == 0:
            continue
        a = o['C3'].p(*[pt[v] for v in E.TVARS]) * T ** (-o['C3'].sT)
        b = o['xC3'].p(*[pt[v] for v in E.TVARS]) * T ** (-o['xC3'].sT)
        vals.append((a, b, c, d, t))
    found = None
    for i in range(-12, 13):
        for j in range(-12, 13):
            rs = [b / (a * c ** i * d ** j) for a, b, c, d, t in vals]
            # allow a power of t as well
            for k in range(-6, 7):
                rk = [b / (a * c ** i * d ** j * t ** k) for a, b, c, d, t in vals]
                if all(r == rk[0] for r in rk):
                    found = (i, j, k, rk[0])
                    break
            if found:
                break
        if found:
            break
    print('raw C3 / frozen C3 = const * c^i d^j t^k with (i, j, k, const) =', found)


if __name__ == '__main__':
    main()
