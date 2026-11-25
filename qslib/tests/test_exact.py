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


# ---------------------------------------------------------------------------------------------------------------------
# multi-modular reconstruction
# ---------------------------------------------------------------------------------------------------------------------

def test_primes_below():
    import flint
    assert exact.primes_below(65522, 3) == [65521, 65519, 65497]
    assert exact.primes_below(65522, 2, exclude=[65519]) == [65521, 65497]
    big = exact.primes_below(2**31, 20)
    assert big[0] == 2**31 - 1 and big == sorted(big, reverse=True) and all(flint.fmpz(q).is_prime() for q in big)
    gaps = range(big[-1], 2**31)
    assert sum(1 for q in gaps if flint.fmpz(q).is_prime()) == 20          # none skipped
    with pytest.raises(ValueError):
        exact.primes_below(10, 5)                                         # 7, 5, 3, 2 only


def test_crt():
    rng = random.Random(3)
    ms = exact.primes_below(2**31, 6)
    x = rng.randrange(1, 2**180)
    a, M = exact.crt([x % m for m in ms], ms)
    assert a == x and M == ms[0] * ms[1] * ms[2] * ms[3] * ms[4] * ms[5]
    assert exact.crt([2, 3], [5, 7]) == (17, 35)
    with pytest.raises(ValueError):
        exact.crt([1, 1], [6, 9])


def rational_data(seed=1, n=60, bits=60):
    """A random dictionary of rationals (exponent tuples as keys) and its residues at 31-bit primes."""
    rng = random.Random(seed)
    vals = {}
    while len(vals) < n:
        key = tuple(rng.randrange(4) for _ in range(3))
        den = 1
        for q in rng.sample([2, 3, 5, 7, 11, 13, 101], 3):
            den *= q ** rng.randrange(1, 4)
        vals[key] = Fraction(rng.randrange(-2**bits, 2**bits), den) or Fraction(1)
    return vals


def residues(vals, primes):
    return {q: {k: exact.mod_p(v, q) for k, v in vals.items()} for q in primes}


def test_reconstruct_recovers_rationals_and_validates():
    vals = rational_data()
    crtp = exact.primes_below(2**31, 6)
    hold = [65521, 65519]
    rec = exact.reconstruct(residues(vals, crtp + hold), crtp, hold)
    assert rec.ok and rec.values == vals and not rec.failures and not rec.problems, rec.summary()
    assert rec.modulus_bits > 180 and rec.max_bits <= 61 and all(v.denominator for v in vals.values())
    assert rec.denominator_lcm % max(v.denominator for v in vals.values()) == 0
    assert rec.summary().startswith("OK: 60 values from 6 CRT primes")
    # the height profile: nothing with one prime, everything with all of them
    prof = rec.height_profile()
    assert prof[1] < 60 and prof[6] == 60 and sorted(prof) == list(prof) and rec.heights(6) == 60


def test_reconstruct_with_too_few_primes_lists_the_failures():
    vals = rational_data()
    crtp = exact.primes_below(2**31, 2)
    rec = exact.reconstruct(residues(vals, crtp + [65521]), crtp, [65521])
    assert not rec.ok and len(rec.failures) > 50 and not rec.problems
    assert any("more primes needed" in r for r in rec.failures.values()) and rec.summary().startswith("FAILED")


def test_reconstruct_fails_closed():
    vals = rational_data(n=20)
    crtp = exact.primes_below(2**31, 6)
    good = residues(vals, crtp + [65521, 65519])
    key = next(iter(vals))
    # a planted wrong residue at a hold-out prime
    bad = {q: dict(d) for q, d in good.items()}
    bad[65519][key] = (bad[65519][key] + 1) % 65519
    rec = exact.reconstruct(bad, crtp, [65521, 65519])
    assert not rec.ok and "disagrees" in rec.failures[key]
    # a key non-zero at a hold-out prime but at no CRT prime
    bad = {q: dict(d) for q, d in good.items()}
    bad[65521][(9, 9, 9)] = 5
    rec = exact.reconstruct(bad, crtp, [65521, 65519])
    assert not rec.ok and "at no CRT prime" in rec.failures[(9, 9, 9)]
    # a hold-out prime that divides a denominator
    rec = exact.reconstruct({q: {(0,): exact.mod_p(Fraction(1, 3), q)} for q in crtp}
                            | {3: {(0,): 0}}, crtp, [3], required=())
    assert not rec.ok and "divides the denominator" in rec.failures[(0,)]
    # 65521 with another structure (an unlucky prime): dropped, and as it is required the result fails
    struct = {q: "A" for q in good} | {65521: "B"}
    rec = exact.reconstruct(good, crtp, [65521, 65519], structure=struct)
    assert not rec.ok and rec.dropped == [65521] and "required prime 65521 was dropped" in rec.problems[0]
    assert rec.holdout_primes == [65519] and rec.values == vals          # the values themselves are fine
    # an unlucky CRT prime is dropped and listed; the result stands
    struct = {q: "A" for q in good} | {crtp[0]: "B"}
    rec = exact.reconstruct(good, crtp, [65521, 65519], structure=lambda q: struct[q])
    assert rec.ok and rec.dropped == [crtp[0]] and rec.crt_primes == crtp[1:] and rec.values == vals
    # 65521 missing, not given, or no hold-out prime at all
    rec = exact.reconstruct({q: d for q, d in good.items() if q != 65521}, crtp, [65521, 65519])
    assert not rec.ok and rec.missing == [65521] and "required prime 65521 has no data" in rec.problems
    rec = exact.reconstruct(good, crtp, [65519])
    assert not rec.ok and "not among the primes given" in rec.problems[0]
    assert exact.reconstruct(good, crtp, [65519], required=()).ok
    rec = exact.reconstruct(good, crtp + [65521], [], required=())
    assert not rec.ok and "no hold-out prime left" in rec.problems[0]
    # no strict majority of structures
    rec = exact.reconstruct(good, crtp[:1], [65521], structure={crtp[0]: "A", 65521: "B"})
    assert not rec.ok and "no strict majority" in rec.problems[0]
    with pytest.raises(ValueError):
        exact.reconstruct(good, crtp, [crtp[0]])


def test_rational_function_recovers_and_refuses():
    p = 65521
    num, den = [5, 0, 3], [7, 2, 0, 1]                      # (3 t^2 + 5) / (t^3 + 2 t + 7)
    ev = lambda c, t: sum(a * pow(t, i, p) for i, a in enumerate(c)) % p
    f = lambda t: ev(num, t) * pow(ev(den, t), -1, p) % p
    rng = random.Random(5)
    ts = [t for t in rng.sample(range(1, p), 40) if ev(den, t)][:20]
    assert exact.rational_function(ts, [f(t) for t in ts], p) == (num, den)
    # a planted wrong sample, among the fitting ones or among the hold-out ones
    for i in (3, 17):
        vs = [f(t) for t in ts]
        vs[i] = (vs[i] + 1) % p
        assert exact.rational_function(ts, vs, p) is None
    # a polynomial, the zero function; too few samples for the degree
    assert exact.rational_function(ts, [ev([1, 2, 3], t) for t in ts], p) == ([1, 2, 3], [1])
    assert exact.rational_function(ts, [0] * len(ts), p) == ([0], [1])
    assert exact.rational_function(ts[:12], [f(t) for t in ts[:12]], p) is None
    with pytest.raises(ValueError):
        exact.rational_function([1, 1, 2], [0, 0, 0], p, holdout=1)
