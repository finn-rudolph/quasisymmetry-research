"""X162 independent disk check. No lane imports.

Take the linear displacement and a free binormal term. Compute the
degree-m variation of both Cartesian covariant residuals, including
the new radial harmonic. Solve for the free term, then differentiate
that solve. Compare with disk.md. All symbols are exact.
"""
import traceback
from sympy import Matrix, Poly, cancel, diff, expand, symbols

x, y, n, k, L, sigma, tau, d_sigma, f, df = symbols(
    "x y n k L sigma tau d_sigma f df"
)
a, b, c, d = symbols("a b c d")
p = L - n*sigma
I2 = symbols("I2")
q = x*x + y*y


def turn(u):
    return x*diff(u, y) - y*diff(u, x)


def axial(u, rates):
    return sum(diff(u, t)*v for t, v in rates.items())


def velocity(X, rates):
    N, B, T = X
    return X.applyfunc(lambda u: axial(u, rates) + n*turn(u)) + Matrix(
        [k*T-tau*B, tau*N, -k*N]
    )


def covariant_variation(m, h, rates):
    base = Matrix([x/k, k*(sigma*x+y), 0])
    variation = Matrix([0, f*x**m, 0])
    W, V = velocity(base, rates), velocity(variation, rates)
    first = diff(W.dot(base.diff(y)), x) - diff(W.dot(base.diff(x)), y)
    assert cancel(first - (k**2*d_sigma + 2*tau + n*(k**-2+k**2*(1+sigma**2)))) == 0
    assert cancel(first.subs(d_sigma, -n*(1+sigma**2+k**-4)-2*(tau-I2)/k**2)-2*I2) == 0
    forms = []
    for z in (x, y):
        forms.append(V.dot(base.diff(z)) + W.dot(variation.diff(z)) - z*h)
    curl = expand(diff(forms[1], x) - diff(forms[0], y))
    expected = m*k*((df+(2*n*sigma-L)*f)*x**(m-1)-(m-1)*n*f*x**(m-2)*y) + turn(h)
    assert expand(curl - expected) == 0
    radial = x*forms[0] + y*forms[1]
    angular = -y*forms[0] + x*forms[1]
    assert expand((m+1)*angular - turn(radial) - q*curl) == 0
    return Poly(curl/(m+1), x, y)


def test(m, h, low_mode, high_mode, expected):
    rates = {k:k*L, sigma:d_sigma, f:df, a:-low_mode*n*b, b:low_mode*n*a,
             c:-high_mode*n*d, d:high_mode*n*c}
    assert expand(axial(h, rates)+n*turn(h)) == 0
    terminal = covariant_variation(m, h, rates)
    coeff = [terminal.coeff_monomial(x**(m-1-j)*y**j) for j in range(m)]
    pivot = diff(coeff[1], f)
    assert cancel(pivot+m*(m-1)*n*k/(m+1)) == 0
    val = cancel(-coeff[1].subs(f, 0)/pivot)
    dval = axial(val, rates)
    changed = [cancel(v.subs({f:val, df:dval})) for v in coeff]
    assert changed[1] == 0
    rows = [(m-1)*n*changed[0]] + changed[2:]
    assert len(rows) == len(expected)
    for val, ref in zip(rows, expected):
        assert cancel(val-ref) == 0
    print("j", m-1, "m", m, "verified Q then C by column", [expand(v) for v in rows])


def main():
    test(2, a*x+b*y, 1, 0, [2*(p*a+n*b)/3])
    test(3, a*(x*x-y*y)+2*b*x*y, 2, 0, [2*p*a+3*n*b, -b/2])
    test(4, q*(a*x+b*y)+c*(x**3-3*x*y*y)+d*(3*x*x*y-y**3), 1, 3,
         [(2*p*(a+9*c)+4*n*(b+9*d))/5, (b-9*d)/5, (3*c-a)/5])
    test(5, q*(a*(x*x-y*y)+2*b*x*y)+c*(x**4-6*x*x*y*y+y**4)+4*d*x*y*(x*x-y*y), 2, 4,
         [(4*p*(a+4*c)+8*n*(b+5*d))/3, -4*d, (-2*a+8*c)/3, (-b+2*d)/3])
    print("PASS. Riccati, transport, two terminal projections, pivot, all four degree increments.")


if __name__ == "__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)

