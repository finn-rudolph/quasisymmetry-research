"""Exact-arithmetic helpers: rationals, residues mod p, rational reconstruction, sympy <-> python-flint.

Everything here is exact: floats are refused, never rounded.  Only the standard library is imported at module level;
sympy and python-flint are imported inside the functions that need them.

    to_fraction('-9/4')                  -> Fraction(-9, 4)
    mod_p('-9/4', 65521)                 -> 16378
    rational_reconstruction(16378, 65521) -> Fraction(-9, 4)
    is_prime(65521)                      -> True
    poly_terms(f)                        -> (names, {exponents: Fraction}, modulus)   f: flint mpoly, sympy Expr/Poly
    sympy_to_flint(expr, ['x', 'y'])     -> fmpq_mpoly;  flint_to_sympy(f) -> sympy expression
    primes_below(2**31, 20)              -> the 20 largest primes below 2^31, descending
    crt([2, 3], [5, 7])                  -> (17, 35)
    reconstruct(data, crt_primes, holdout_primes, required=(65521,))  -> Reconstruction (multi-modular, validated)
    rational_function(ts, vals, p)       -> (numerator, denominator) coefficient lists mod p, or None (Pade, checked)
"""
from __future__ import annotations

import dataclasses
import operator
from collections import Counter
from fractions import Fraction
from math import gcd, isqrt

__all__ = ["to_fraction", "mod_p", "rational_reconstruction", "is_prime", "poly_terms", "sympy_to_flint",
           "flint_to_sympy", "primes_below", "crt", "Reconstruction", "reconstruct", "rational_function"]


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


# ---------------------------------------------------------------------------------------------------------------------
# multi-modular reconstruction (P2 of rounds/R11/qslib_check/PROPOSALS.md)
# ---------------------------------------------------------------------------------------------------------------------

def primes_below(n: int, count: int, exclude=()) -> list:
    """The `count` largest primes below n, in descending order, skipping those in `exclude` (deterministic:
    is_prime).  E.g. primes_below(2**31, 20) for msolve's 31-bit primes, primes_below(65522, 3) = [65521, 65519,
    65497].  ValueError if there are fewer than `count` such primes."""
    n, count = operator.index(n), operator.index(count)
    skip = set(operator.index(q) for q in exclude)
    out, q = [], n - 1
    while len(out) < count:
        if q < 2:
            raise ValueError("fewer than %d primes below %d (outside the exclusions)" % (count, n))
        if q not in skip and is_prime(q):
            out.append(q)
        q -= 1
    return out


def crt(residues, moduli):
    """Chinese remainder theorem: (a, M) with a = r_i mod m_i for every i, 0 <= a < M = prod m_i.  The moduli must be
    pairwise coprime (ValueError otherwise)."""
    residues, moduli = list(residues), list(moduli)
    if len(residues) != len(moduli) or not moduli:
        raise ValueError("crt needs one residue per modulus and at least one modulus")
    a, M = 0, 1
    for r, m in zip(residues, moduli):
        m = operator.index(m)
        if m < 2 or gcd(M, m) != 1:
            raise ValueError("moduli must be >= 2 and pairwise coprime (%d)" % m)
        t = (operator.index(r) - a) * pow(M, -1, m) % m
        a, M = a + M * t, M * m
    return a, M


@dataclasses.dataclass
class Reconstruction:
    """Result of reconstruct().

    ok            : True only if every key was reconstructed and confirmed at every hold-out prime and no problem
                    below occurred.  A candidate over Q, validated at the hold-out primes: a CLAIM; exact only after
                    a check over Q (qslib.singular.check_basis, or an identity).
    values        : {key: Fraction}, the non-zero reconstructed values (also when not ok: then do not use them)
    failures      : {key: reason} of the keys that failed (no reconstruction, a disagreeing hold-out prime, a hold-out
                    prime dividing the denominator, non-zero at a hold-out prime but at no CRT prime)
    problems      : reasons that concern the primes: a required prime dropped or missing, no hold-out prime left, no
                    CRT prime, no majority structure
    dropped       : primes left out because their structure differs from the majority (their structures in
                    `structures`); missing: primes asked for without data
    crt_primes, holdout_primes: the primes used;  modulus_bits: bits of the CRT modulus;  max_bits: largest bit
                    length of a numerator or denominator;  denominator_lcm: lcm of the denominators"""
    ok: bool
    values: dict
    failures: dict
    problems: list
    dropped: list
    missing: list
    structures: dict
    crt_primes: list
    holdout_primes: list
    modulus_bits: int
    max_bits: int
    denominator_lcm: int
    data: dict = dataclasses.field(repr=False, default_factory=dict)

    def summary(self) -> str:
        """One line: OK / FAILED, counts, bits, primes used, dropped, the first reasons."""
        head = "%s: %d values from %d CRT primes (%d bits; largest %d bits), validated at %s" % (
            "OK" if self.ok else "FAILED", len(self.values), len(self.crt_primes), self.modulus_bits, self.max_bits,
            self.holdout_primes or "no prime")
        if self.dropped:
            head += "; dropped (other structure): %s" % self.dropped
        if self.missing:
            head += "; missing: %s" % self.missing
        why = self.problems + ["%d keys failed, e.g. %r: %s" % (len(self.failures), k, r)
                               for k, r in list(self.failures.items())[:1]]
        return head + ("; " + "; ".join(why) if why else "")

    def heights(self, n: int, keys=None) -> int:
        """How many keys (default: all keys seen at the CRT primes) are reconstructed from the FIRST n CRT primes and
        confirmed at every hold-out prime.  Over n this tells size (steady growth: more primes will do) from form
        (flat: the values are not small rationals, e.g. M83's block-order tails; M85's hprofile.py)."""
        primes = self.crt_primes[:n]
        if not primes:
            return 0
        if keys is None:
            keys = set().union(*(self.data[q].keys() for q in self.crt_primes))
        count = 0
        for key in keys:
            a, M = crt([self.data[q].get(key, 0) for q in primes], primes)
            v = rational_reconstruction(a, M)
            if v is not None and _confirmed(v, key, self.holdout_primes, self.data):
                count += 1
        return count

    def height_profile(self, ns=None, keys=None) -> dict:
        """{n: heights(n)} for n in ns (default 1, 2, 4, 8, ... and the number of CRT primes)."""
        if ns is None:
            ns, k = [], 1
            while k < len(self.crt_primes):
                ns.append(k)
                k *= 2
            ns.append(len(self.crt_primes))
        if keys is None:
            keys = set().union(*(self.data[q].keys() for q in self.crt_primes)) if self.crt_primes else set()
        return {n: self.heights(n, keys) for n in ns}


def _confirmed(v, key, holdout, data):
    for q in holdout:
        d = v.denominator % q
        if d == 0 or (v.numerator * pow(d, -1, q) - data[q].get(key, 0)) % q:
            return False
    return True


def reconstruct(data, crt_primes, holdout_primes, required=(65521,), structure=None) -> Reconstruction:
    """Rational numbers from their residues at several primes: CRT over `crt_primes`, rational reconstruction, and
    validation at every prime of `holdout_primes`.  Fails closed (Reconstruction.ok False) whenever anything is off.

    data          : {p: {key: residue mod p}}; keys are any hashables (exponent tuples, (element, monomial), ...);
                    a key missing at a prime is 0 there.  Primes without data are listed in `missing`.
    crt_primes    : primes whose residues are combined; holdout_primes: primes that only check the result.
    required      : primes that must be among the primes used (CRT or hold-out), not missing, not dropped (default
                    65521: M83's referee, Errors 2: a validation prime among the dropped ones is not harmless).  Pass
                    required=() when no prime is required.
    structure     : None, a dict {p: hashable} or a function p -> hashable (e.g. the set of leading monomials of a
                    basis mod p).  Primes whose structure differs from the strict majority are DROPPED and listed
                    (unlucky primes); no strict majority is a problem.
    Each key fails if its rational reconstruction (bounds sqrt(M/2): unique) does not exist, if a hold-out prime
    divides its denominator or disagrees with it, or if it is non-zero at a hold-out prime but at no CRT prime.
    Evidence: the values are a candidate over Q validated at the hold-out primes (a CLAIM); exact only after a check
    over Q.  Cost: pure Python, about (number of keys) x (number of primes) big-integer steps."""
    crt_primes = [operator.index(q) for q in crt_primes]
    holdout_primes = [operator.index(q) for q in holdout_primes]
    if set(crt_primes) & set(holdout_primes) or len(set(crt_primes)) != len(crt_primes) \
            or len(set(holdout_primes)) != len(holdout_primes):
        raise ValueError("the CRT primes and the hold-out primes must be distinct")
    problems = []
    asked = crt_primes + holdout_primes
    missing = [q for q in asked if q not in data]
    have = [q for q in asked if q in data]
    structures, dropped = {}, []
    if structure is not None:
        get = structure.get if isinstance(structure, dict) else structure
        structures = {q: get(q) for q in have}
        counts = Counter(structures.values()).most_common(2)
        if counts and (len(counts) == 1 or counts[0][1] > counts[1][1]):
            common = counts[0][0]
            dropped = [q for q in have if structures[q] != common]
        elif counts:
            problems.append("no strict majority among the structures (%s)" % ", ".join(
                "%d primes" % c for _, c in counts))
            dropped = list(have)
    use_crt = [q for q in crt_primes if q in data and q not in dropped]
    use_hold = [q for q in holdout_primes if q in data and q not in dropped]
    for q in required:
        if q in dropped:
            problems.append("required prime %d was dropped (its structure differs from the majority)" % q)
        elif q in missing:
            problems.append("required prime %d has no data" % q)
        elif q not in asked:
            problems.append("required prime %d is not among the primes given (pass required=() if none is)" % q)
    if not use_crt:
        problems.append("no CRT prime left")
    if not use_hold:
        problems.append("no hold-out prime left: nothing validates the result")
    values, failures, max_bits, lcm = {}, {}, 0, 1
    sub = {q: data[q] for q in use_crt + use_hold}
    if use_crt:
        M = 1
        for q in use_crt:
            M *= q
        # the CRT basis: a = sum r_q e_q mod M
        basis = [(M // q) * pow((M // q) % q, -1, q) % M for q in use_crt]
        keys = set().union(*(data[q].keys() for q in use_crt))
        for key in keys:
            a = sum(data[q].get(key, 0) * e for q, e in zip(use_crt, basis)) % M
            v = rational_reconstruction(a, M)
            if v is None:
                failures[key] = "no rational reconstruction modulo the %d-bit CRT modulus (more primes needed)" % (
                    M.bit_length())
                continue
            for q in use_hold:
                d = v.denominator % q
                if d == 0:
                    failures[key] = "hold-out prime %d divides the denominator of %s" % (q, v)
                    break
                if (v.numerator * pow(d, -1, q) - data[q].get(key, 0)) % q:
                    failures[key] = "hold-out prime %d disagrees with %s" % (q, v)
                    break
            else:
                if v:
                    values[key] = v
                    max_bits = max(max_bits, abs(v.numerator).bit_length(), v.denominator.bit_length())
                    lcm = lcm * v.denominator // gcd(lcm, v.denominator)
        for q in use_hold:
            for key, r in data[q].items():
                if key not in keys and r % q:
                    failures.setdefault(key, "non-zero at hold-out prime %d but at no CRT prime" % q)
        bits = M.bit_length()
    else:
        bits = 0
    return Reconstruction(not problems and not failures, values, failures, problems, dropped, missing, structures,
                          use_crt, use_hold, bits, max_bits, lcm, sub)


def rational_function(ts, vals, p: int, holdout: int = 8):
    """A rational function num/den over F_p from its values: (num, den) as coefficient lists (low degree first, den
    monic, gcd 1) or None.  The first len(ts) - holdout samples determine the candidates (Pade: extended Euclid on
    the interpolating polynomial and prod (x - t)), deg num + deg den < len(ts) - holdout; a candidate is returned
    only if it reproduces EVERY sample (den non-zero there), the `holdout` last ones included.  So a planted wrong
    sample gives None.  ts: distinct residues mod p.  Evidence: a candidate mod p (a CLAIM about the function);
    the hold-out samples make a wrong candidate unlikely, not impossible.  Needs python-flint."""
    import flint
    ts = [operator.index(t) % p for t in ts]
    vals = [operator.index(v) % p for v in vals]
    if len(ts) != len(vals) or len(set(ts)) != len(ts):
        raise ValueError("one value per sample point, and distinct sample points mod p")
    n = len(ts) - holdout
    if n < 1 or holdout < 1:
        raise ValueError("need at least one fitting and one hold-out sample")
    x = flint.nmod_poly([0, 1], p)
    # Newton interpolation through the first n samples
    coef = list(vals[:n])
    for j in range(1, n):
        for i in range(n - 1, j - 1, -1):
            coef[i] = (coef[i] - coef[i - 1]) * pow((ts[i] - ts[i - j]) % p, -1, p) % p
    P = flint.nmod_poly([coef[-1]], p)
    for i in range(n - 2, -1, -1):
        P = P * (x - ts[i]) + coef[i]
    m = flint.nmod_poly([1], p)
    for t in ts[:n]:
        m = m * (x - t)

    def fits(num, den):
        for t, v in zip(ts, vals):
            d = int(den(t))
            if d == 0 or int(num(t)) * pow(d, -1, p) % p != v:
                return False
        return True

    r0, r1 = m, P % m
    s0, s1 = flint.nmod_poly([0], p), flint.nmod_poly([1], p)
    while True:
        if not s1.is_zero() and r1.degree() + s1.degree() < n:
            g = r1.gcd(s1)
            num, den = r1 // g, s1 // g
            c = pow(int(den.leading_coefficient()), -1, p)
            num, den = num * c, den * c
            if fits(num, den):
                return [int(a) for a in num.coeffs()] or [0], [int(a) for a in den.coeffs()]
        if r1.is_zero():
            return None
        q = r0 // r1
        r0, r1 = r1, r0 - q * r1
        s0, s1 = s1, s0 - q * s1
