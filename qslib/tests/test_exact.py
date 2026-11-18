"""Tests of qslib.exact (pure Python plus sympy / python-flint conversions; a few seconds)."""
import random
from fractions import Fraction

import pytest

from qslib import exact


def test_to_fraction_accepts_exact_inputs():
    import flint
    import sympy
    assert exact.to_fraction(3) == 3
    assert exact.to_fraction("-9/4") == Fraction(-9, 4)
    assert exact.to_fraction(" 6 ") == 6
    assert exact.to_fraction("0.25") == Fraction(1, 4)
    assert exact.to_fraction(Fraction(2, 6)) == Fraction(1, 3)
    assert exact.to_fraction(flint.fmpq(-3, 2)) == Fraction(-3, 2)
    assert exact.to_fraction(flint.fmpz(7)) == 7
    assert exact.to_fraction(sympy.Rational(5, 7)) == Fraction(5, 7)
    assert exact.to_fraction(sympy.Integer(-2)) == -2


@pytest.mark.parametrize("bad", [0.5, True, None, object()])
def test_to_fraction_refuses_inexact(bad):
    with pytest.raises(TypeError):
        exact.to_fraction(bad)


def test_to_fraction_refuses_sympy_float_and_symbol():
    import sympy
    with pytest.raises(TypeError):
        exact.to_fraction(sympy.Float(0.5))
    with pytest.raises(TypeError):
        exact.to_fraction(sympy.Symbol("x"))
    with pytest.raises(ValueError):
        exact.to_fraction("x/2")


def test_mod_p():
    p = 65521
    assert exact.mod_p("-9/4", p) == (-9 * pow(4, -1, p)) % p == 16378
    assert exact.rational_reconstruction(16378, p) == Fraction(-9, 4)
    assert exact.mod_p(-1, p) == p - 1
    assert exact.mod_p(2**64 + 9, p) == (2**64 + 9) % p
    assert exact.mod_p(Fraction(1, 3), 32003) * 3 % 32003 == 1
    with pytest.raises(ZeroDivisionError):
        exact.mod_p(Fraction(1, 65521), p)


def test_rational_reconstruction_round_trip():
    rng = random.Random(1)
    for m in (65521, 32003, 2**61 - 1, 65521 * 32003):
        bound = exact.isqrt((m - 1) // 2)
        for _ in range(200):
            n, d = rng.randint(-bound, bound), rng.randint(1, bound)
            f = Fraction(n, d)
            if exact.gcd(f.denominator, m) != 1:
                continue
            a = f.numerator * pow(f.denominator, -1, m) % m
            assert exact.rational_reconstruction(a, m) == f


def test_rational_reconstruction_none_and_bounds():
    # 1/2 mod 7 = 4: with bounds 1 and 1 there is no solution; with the default (1, 3) it is found
    assert exact.rational_reconstruction(4, 7, num_bound=1, den_bound=1) is None
    assert exact.rational_reconstruction(4, 7) == Fraction(1, 2)
    # every returned value satisfies the congruence and the bounds
    m = 10007
    for a in range(0, m, 37):
        f = exact.rational_reconstruction(a, m)
        if f is not None:
            assert (f.numerator - a * f.denominator) % m == 0
            assert abs(f.numerator) <= exact.isqrt((m - 1) // 2)
    with pytest.raises(ValueError):
        exact.rational_reconstruction(1, 1)


def test_is_prime_against_flint():
    import flint
    rng = random.Random(2)
    sample = list(range(-3, 2000)) + [65521, 32003, 32009, 65520, 2**31 - 1, 2**31 + 11, 2**61 - 1, 1000000007,
                                      3215031751, 341550071728321, 3825123056546413051]     # strong pseudoprimes
    sample += [rng.randrange(2**40, 2**64) | 1 for _ in range(300)]
    for n in sample:
        assert exact.is_prime(n) == (n > 1 and bool(flint.fmpz(n).is_prime())), n
    with pytest.raises(ValueError):
        exact.is_prime(10**30 + 57)


def test_poly_terms_flint_types():
    import flint
    cq = flint.fmpq_mpoly_ctx.get(["x", "y"], flint.Ordering.degrevlex)
    x, y = cq.gens()
    names, terms, mod = exact.poly_terms(flint.fmpq(2, 3) * x**2 * y - y + 5)
    assert names == ("x", "y") and mod is None
    assert terms == {(2, 1): Fraction(2, 3), (0, 1): Fraction(-1), (0, 0): Fraction(5)}
    cz = flint.fmpz_mpoly_ctx.get(["u", "v"], flint.Ordering.lex)
    u, v = cz.gens()
    assert exact.poly_terms(7 * u**3 - v)[1] == {(3, 0): 7, (0, 1): -1}
    cn = flint.nmod_mpoly_ctx.get(["a", "b"], 65521, flint.Ordering.degrevlex)
    a, b = cn.gens()
    names, terms, mod = exact.poly_terms(3 * a * b - 1)
    assert mod == 65521 and terms == {(1, 1): 3, (0, 0): 65520}
    cm = flint.fmpz_mod_mpoly_ctx.get(["a"], 2**61 - 1, flint.Ordering.degrevlex)
    names, terms, mod = exact.poly_terms(cm.gens()[0] * 5 - 7)
    assert mod == 2**61 - 1 and terms == {(1,): 5, (0,): 2**61 - 8}
    assert exact.poly_terms(cq.from_dict({}))[1] == {}


def test_poly_terms_sympy_and_dict():
    import sympy
    x, y = sympy.symbols("x y", real=True)                 # assumptions must not matter: matched by name
    names, terms, mod = exact.poly_terms(sympy.Rational(2, 3) * x * (y - 1) ** 2, ["y", "x"])
    assert names == ("y", "x") and mod is None
    assert terms == {(2, 1): Fraction(2, 3), (1, 1): Fraction(-4, 3), (0, 1): Fraction(2, 3)}
    assert exact.poly_terms(x * y - 1)[0] == ("x", "y")    # default: free symbols sorted by name
    assert exact.poly_terms(sympy.Poly(x**2 - 1, x))[1] == {(2,): 1, (0,): -1}
    assert exact.poly_terms(sympy.Integer(5)) == ((), {(): 5}, None)
    assert exact.poly_terms(sympy.Integer(5), ["x"]) == (("x",), {(0,): 5}, None)
    assert exact.poly_terms({(1, 0): "1/2", (0, 0): 0}, ["x", "y"]) == (("x", "y"), {(1, 0): Fraction(1, 2)}, None)
    with pytest.raises(ValueError):
        exact.poly_terms(x * y, ["x"])                     # y is not among the variables
    with pytest.raises(ValueError):
        exact.poly_terms(1 / x, ["x"])                     # not a polynomial
    with pytest.raises(ValueError):
        exact.poly_terms(sympy.sqrt(2) * x, ["x"])         # not rational
    with pytest.raises(ValueError):
        exact.poly_terms({(1, 0): 1})                      # a dict needs the variables
    with pytest.raises(ValueError):
        exact.poly_terms({(1,): 1}, ["x", "y"])            # wrong tuple length
    with pytest.raises(TypeError):
        exact.poly_terms(0.5)


def test_sympy_flint_round_trip():
    import flint
    import sympy
    x, y, z = sympy.symbols("x y z")
    expr = sympy.Rational(3, 7) * x**3 * y - 5 * z**2 + sympy.Rational(1, 2)
    f = exact.sympy_to_flint(expr, ["x", "y", "z"])
    assert isinstance(f, flint.fmpq_mpoly) and f.context().names() == ("x", "y", "z")
    assert sympy.expand(exact.flint_to_sympy(f) - expr) == 0
    p = 65521
    g = exact.sympy_to_flint(expr, ["z", "y", "x"], modulus=p)
    assert isinstance(g, flint.nmod_mpoly) and g.context().names() == ("z", "y", "x")
    assert g.to_dict() == {(0, 1, 3): 3 * pow(7, -1, p) % p, (2, 0, 0): p - 5, (0, 0, 0): pow(2, -1, p)}
    back = exact.flint_to_sympy(g)
    assert exact.sympy_to_flint(back, ["z", "y", "x"], modulus=p) == g
    assert exact.flint_to_sympy(f.context().from_dict({})) == 0
    with pytest.raises(ZeroDivisionError):
        exact.sympy_to_flint(x / p, ["x"], modulus=p)


def test_poly_terms_refuses_sympy_poly_over_finite_field():
    import sympy
    x = sympy.Symbol("x")
    with pytest.raises(ValueError):
        exact.poly_terms(sympy.Poly(3 * x + 5, x, modulus=7))
