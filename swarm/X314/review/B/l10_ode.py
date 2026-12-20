"""Sub-referee B: second route to Lemma 10 (orthogonal.md) (5) and the a^5, a^4 coefficients of section 3.

Instead of the lane's coefficient matching (orthogonal_check.py), integrate by Taylor series the smooth
autonomous system of Lemma 10 section 4 at fixed u, from data at the Y = 0 fold:
  h' = Y * hY,  hY = X (X z1 - Y z2 - A X^2 - B Y^2) / (a Y^2 + b X^2 + X^2 Y^2 / h^2)   [(1) with (3)]
  X' = -h (z2 + a h'/X),   Y' = h (z1 - b hY)                                            [first row of (3)]
  z1' = -a h' z0/X,  z2' = -b hY z0,  z0' = a h' z1/X + b hY z2                         [(3)]
with Y(0)=0, h(0)=1, X(0)=x, z1(0)=z, z2(0)=q, z0(0) = -x z.
Part 1: compare with all four lines of (5) at random rational fold data on q^2 = 1-(1+x^2) z^2.
Part 2: a symbolic, other data random rational, section 3 substitutions X=L/a, d=cb, z=v+cb, B=k a b,
b=1-a; compare the a^5 and a^4 coefficients of h4/c with 6c^2(k/L - c/L^2) and 15 c^2 v/L^2.
"""
import sys
import traceback
import random
import sympy as sp

tau = sp.Symbol("tau")
NT = 6


def tr(e, n=NT):
    e = sp.expand(e)
    return sum(e.coeff(tau, k) * tau**k for k in range(n))


def ser_div(num, den, n=NT):
    """num/den as a truncated series, den(0) != 0"""
    num, den = sp.expand(num), sp.expand(den)
    nn = [num.coeff(tau, i) for i in range(n)]
    dd = [den.coeff(tau, i) for i in range(n)]
    assert dd[0] != 0
    out = []
    for i in range(n):
        out.append(sp.cancel((nn[i] - sum(out[j] * dd[i - j] for j in range(i))) / dd[0]))
    return sum(out[i] * tau**i for i in range(n))


def integrate(a, b, A, B, x, z, q):
    """Taylor data of (h, X, Y, z1) at the fold for given (possibly symbolic) parameters."""
    h = sp.Integer(1); X = x; Y = sp.Integer(0); z1 = z; z2 = q; z0 = -x * z
    for k in range(NT):  # Picard-type order raising: each pass fixes at least one more Taylor order
        hinv2 = ser_div(1, tr(h**2))
        den = tr(a * Y**2 + b * X**2 + X**2 * Y**2 * hinv2)
        hY = ser_div(tr(X * (X * z1 - Y * z2 - A * X**2 - B * Y**2)), den)
        hp = tr(Y * hY)
        Xinv = ser_div(1, X)
        Xp = tr(-h * (z2 + a * hp * Xinv))
        Yp = tr(h * (z1 - b * hY))
        z1p = tr(-a * hp * z0 * Xinv)
        z2p = tr(-b * hY * z0)
        z0p = tr(a * hp * z1 * Xinv + b * hY * z2)
        h = 1 + tr(sp.integrate(hp, tau))
        X = x + tr(sp.integrate(Xp, tau))
        Y = tr(sp.integrate(Yp, tau))
        z1 = z + tr(sp.integrate(z1p, tau))
        z2 = q + tr(sp.integrate(z2p, tau))
        z0 = -x * z + tr(sp.integrate(z0p, tau))
    return h, X, Y, z1


def co(f, k):
    return sp.cancel(sp.factorial(k) * sp.expand(f).coeff(tau, k))


def reduce_q(e, q, qq):
    nu, de = sp.fraction(sp.together(e))
    P = sp.Poly(sp.expand(nu), q)
    nu = sum(cf * qq**(m // 2) * q**(m % 2) for (m,), cf in P.terms())
    return sp.cancel(nu / de)


def main():
    rnd = random.Random(1)
    R = lambda: sp.Rational(rnd.randint(-30, 30), rnd.randint(1, 11))
    ok = True
    n = 0
    while n < 4:
        a, b, A, B, x, s = R(), R(), R(), R(), R(), R()
        if 0 in (a, b, x, s):
            continue
        z = 2 * s / (1 + x**2 + s**2)
        q = 1 - s * z
        assert q**2 + (1 + x**2) * z**2 == 1
        h, X, Y, z1 = integrate(a, b, A, B, x, z, q)
        d = A * x; v = z - d; H = co(h, 2)
        Kf = d * (3 * H + v * z + (a * H + 2 * q**2) / x**2 + 2 * B * d / x)
        Gf = 3 * d * H * (d + a * z) + (v - 3 * d) * Kf
        r = [co(Y, 1) - d, b * H - d * v, co(X, 2) - (-v * x * z - a * H / x), co(z1, 2) - a * H * z,
             co(Y, 3) - Kf, b * co(h, 4) - Gf]
        print("point", n, ": [Y1-d, bH-dv, X2-(5), z1''-(5), Y3-(5), b*h4-(5)] =", r, flush=True)
        ok = ok and all(e == 0 for e in r)
        n += 1
    print("Part 1, (5) at 4 random rational points:", "passed" if ok else "FAILED", flush=True)
    # Part 2 by interpolation in a: for each of 9 rational a, integrate with q symbolic and reduce q^2.
    aa, q = sp.symbols("a q")
    n = 0
    while n < 2:
        c, Lc, v, k0 = R(), R(), R(), R()
        if 0 in (c, Lc):
            continue
        n += 1
        for k in (k0, c / Lc):
            pts = []
            for av in [sp.Rational(m, 3) for m in (-4, -2, -1, 1, 2, 4, 5, 7, 8)]:
                b = 1 - av; x = Lc / av; A = c * b / x; z = v + c * b; B = k * av * b
                qq = 1 - (1 + x**2) * z**2
                h, X, Y, z1 = integrate(av, b, A, B, x, z, q)
                hv = reduce_q(co(h, 4) / c, q, qq)
                Hv = reduce_q(co(h, 2) - c * v, q, qq)
                assert not hv.has(q) and Hv == 0, (hv, Hv)
                pts.append((av, hv))
            P = sp.Poly(sp.interpolate(pts, aa), aa)
            print(" c,L,v,k =", c, Lc, v, k, "; H = c v at all 9 points; interpolated degree in a:", P.degree(),
                  "; a^5 - 6c^2(k/L - c/L^2) =", P.coeff_monomial(aa**5) - 6 * c**2 * (k / Lc - c / Lc**2),
                  "; a^4 =", P.coeff_monomial(aa**4), "; 15c^2v/L^2 =", 15 * c**2 * v / Lc**2, flush=True)
    print("done")


if __name__ == "__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        print("stopped with no answer")
        sys.exit(3)
