"""Exact-arithmetic helpers: rationals, residues mod p, rational reconstruction, sympy <-> python-flint.

Everything here is exact: floats are refused, never rounded.  Only the standard library is imported at module level;
sympy and python-flint are imported inside the functions that need them.

    to_fraction('-9/4')                  -> Fraction(-9, 4)
    mod_p('-9/4', 65521)                 -> 16378
    rational_reconstruction(16378, 65521) -> Fraction(-9, 4)
    is_prime(65521)                      -> True
    poly_terms(f)                        -> (names, {exponents: Fraction}, modulus)   f: flint mpoly, sympy Expr/Poly
    sympy_to_flint(expr, ['x', 'y'])     -> fmpq_mpoly;  flint_to_sympy(f) -> sympy expression
"""
from __future__ import annotations

import operator
from fractions import Fraction
from math import gcd, isqrt

__all__ = ["to_fraction", "mod_p", "rational_reconstruction", "is_prime", "poly_terms", "sympy_to_flint",
           "flint_to_sympy"]


def to_fraction(x) -> Fraction:
    """Exact rational from an int, a Fraction, a string ('3', '-9/4', '0.25'), a flint fmpz / fmpq or a sympy
    Integer / Rational.  A float (or anything else inexact) raises TypeError: pass a string or a Fraction instead."""
    if isinstance(x, bool):
        raise TypeError("a bool is not a rational number")
    if isinstance(x, int):
        return Fraction(x)
    if isinstance(x, Fraction):
        return x
    if isinstance(x, float):
        raise TypeError("a float is not exact: pass a string such as '-9/4' or a Fraction (got %r)" % (x,))
    if isinstance(x, str):
        return Fraction(x.strip())          # ValueError for anything that is not an integer, a/b or a decimal
    p, q = getattr(x, "p", None), getattr(x, "q", None)      # flint fmpq, sympy Rational / Integer
    if p is not None and q is not None and not callable(p) and not callable(q):
        return Fraction(int(p), int(q))
    try:
        return Fraction(operator.index(x))  # flint fmpz, numpy integers
    except TypeError:
        raise TypeError("not an exact rational number: %r (%s)" % (x, type(x).__name__)) from None


def mod_p(x, p: int) -> int:
    """Residue in [0, p) of the rational x modulo the prime p.  ZeroDivisionError if p divides the denominator of x
    (the number has no image in F_p: choose another prime or another parameter value)."""
    f = to_fraction(x)
    d = f.denominator % p
    if d == 0:
        raise ZeroDivisionError("the denominator of %s is divisible by %d" % (f, p))
    return f.numerator * pow(d, -1, p) % p


def rational_reconstruction(a: int, m: int, num_bound: int | None = None, den_bound: int | None = None):
    """The rational n/d with n = a*d (mod m), |n| <= num_bound, 0 < d <= den_bound, gcd(n, d) = gcd(d, m) = 1, or None
    if there is none.  Defaults: num_bound = floor(sqrt((m-1)/2)), den_bound = the largest D with
    2*num_bound*D < m; whenever 2*num_bound*den_bound < m the answer is unique.  A reconstructed number is a
    candidate, not a proof: check it (e.g. at another prime)."""
    if m < 2:
        raise ValueError("modulus must be >= 2")
    if num_bound is None:
        num_bound = isqrt((m - 1) // 2)
    if den_bound is None:
        den_bound = (m - 1) // (2 * num_bound) if num_bound > 0 else m - 1
    a %= m
    r0, r1, t0, t1 = m, a, 0, 1
    while r1 > num_bound:
        q = r0 // r1
        r0, r1 = r1, r0 - q * r1
        t0, t1 = t1, t0 - q * t1
    if t1 == 0 or abs(t1) > den_bound:
        return None
    n, d = (r1, t1) if t1 > 0 else (-r1, -t1)
    if gcd(n, d) != 1 or gcd(d, m) != 1:
        return None
    return Fraction(n, d)


_MR_BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)
_MR_LIMIT = 3317044064679887385961981       # the 13 bases above are a proof of primality below this bound


def is_prime(n: int) -> bool:
    """Deterministic primality test (Miller-Rabin with the first 13 primes as bases, a proof for n < 3.3e24).
    ValueError above that bound."""
    n = operator.index(n)
    if n < 2:
        return False
    for q in _MR_BASES:
        if n % q == 0:
            return n == q
    if n >= _MR_LIMIT:
        raise ValueError("is_prime is deterministic only below 3.3e24")
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in _MR_BASES:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def poly_terms(poly, variables=None):
    """Terms of a polynomial as exact data: returns (names, terms, modulus).

    names   : tuple of variable names; terms: {exponent tuple: Fraction} without zero coefficients;
    modulus : None for coefficients in Z or Q; the modulus for a flint nmod_mpoly / fmpz_mod_mpoly (the coefficients
              are then the representatives in [0, modulus)).
    Accepted: flint fmpz_mpoly, fmpq_mpoly, nmod_mpoly, fmpz_mod_mpoly (names from its context); a sympy Poly; a sympy
    expression (polynomial with rational coefficients; variables = its free symbols sorted by name unless `variables`
    names them, in the wanted order); a dict {exponent tuple: coefficient} (then `variables` is required)."""
    if isinstance(poly, dict):
        if variables is None:
            raise ValueError("a dict of terms needs the list of variable names")
        names = tuple(variables)
        terms = {}
        for mon, c in poly.items():
            mon = tuple(operator.index(e) for e in mon)
            if len(mon) != len(names) or any(e < 0 for e in mon):
                raise ValueError("exponent tuple %r does not fit the %d variables" % (mon, len(names)))
            c = to_fraction(c)
            if c:
                terms[mon] = c
        return names, terms, None
    if hasattr(poly, "to_dict") and hasattr(poly, "context"):           # python-flint mpoly
        ctx = poly.context()
        names = tuple(ctx.names())
        modulus = int(ctx.modulus()) if hasattr(ctx, "modulus") else None
        terms = {tuple(int(e) for e in mon): to_fraction(c) for mon, c in poly.to_dict().items()}
        return names, {m: c for m, c in terms.items() if c}, modulus
    import sympy
    if isinstance(poly, sympy.Poly):
        if poly.get_domain().is_FiniteField:
            raise ValueError("sympy Poly over a finite field: pass the polynomial over ZZ/QQ (or a flint nmod_mpoly)")
        P, names = (poly, tuple(str(g) for g in poly.gens)) if variables is None else _sympy_poly(poly.as_expr(), variables)
    elif isinstance(poly, sympy.Expr):
        P, names = _sympy_poly(poly, variables)
    else:
        raise TypeError("not a polynomial qslib understands: %s" % type(poly).__name__)
    terms = {}
    for mon, c in P.terms():
        if not c.is_Rational:
            raise ValueError("coefficient %s is not a rational number" % (c,))
        if c:
            terms[tuple(int(e) for e in mon[:len(names)])] = Fraction(int(c.p), int(c.q))
    return names, terms, None


def _sympy_poly(expr, variables):
    """(sympy.Poly of expr over QQ, names) in the symbols named by `variables` (default: its free symbols sorted by
    name).  Symbols are matched by NAME, so assumptions on the caller's symbols do not matter."""
    import sympy
    expr = sympy.sympify(expr)
    byname = {}
    for s in expr.free_symbols:
        if s.name in byname:
            raise ValueError("two different symbols are both called %r" % s.name)
        byname[s.name] = s
    names = tuple(sorted(byname)) if variables is None else tuple(variables)
    missing = sorted(set(byname) - set(names))
    if missing:
        raise ValueError("the expression contains symbols not among the variables: %s" % ", ".join(missing))
    gens = [byname.get(n, sympy.Symbol(n)) for n in names] or [sympy.Dummy("c")]   # a constant needs one generator
    try:
        return sympy.Poly(expr, *gens, domain="QQ"), names
    except (sympy.PolynomialError, sympy.CoercionFailed, sympy.GeneratorsError) as e:
        raise ValueError("not a polynomial with rational coefficients in %s: %s" % (", ".join(names), e)) from None


def sympy_to_flint(expr, names, modulus: int | None = None):
    """sympy expression or Poly -> flint polynomial in the variables `names` (this order, degrevlex):
    an fmpq_mpoly if modulus is None, else an nmod_mpoly over Z/modulus (prime modulus below 2^63; a denominator
    divisible by the modulus raises ZeroDivisionError)."""
    import flint
    names = list(names)
    _, terms, _ = poly_terms(expr, names)
    if modulus is None:
        ctx = flint.fmpq_mpoly_ctx.get(names, flint.Ordering.degrevlex)
        return ctx.from_dict({m: flint.fmpq(c.numerator, c.denominator) for m, c in terms.items()})
    ctx = flint.nmod_mpoly_ctx.get(names, modulus, flint.Ordering.degrevlex)
    return ctx.from_dict({m: mod_p(c, modulus) for m, c in terms.items()})


def flint_to_sympy(poly):
    """flint mpoly (fmpz, fmpq, nmod, fmpz_mod) -> sympy expression in symbols named as in its context.  Residues
    mod p become the integers in [0, p)."""
    import sympy
    names, terms, _ = poly_terms(poly)
    syms = [sympy.Symbol(n) for n in names]
    parts = []
    for mon, c in terms.items():
        t = sympy.Rational(c.numerator, c.denominator)
        for s, e in zip(syms, mon):
            if e:
                t = t * s**e
        parts.append(t)
    return sympy.Add(*parts)
