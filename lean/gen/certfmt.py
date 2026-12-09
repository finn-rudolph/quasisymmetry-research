"""The certificate format of `QS/Defs/CertPoly.lean` and `QS/Defs/CertCheck.lean`, in Python (M169).

A polynomial is a list of (int coefficient, int code); the base-256 digits of the code are the exponents of the
variables x0, x1, ... (for the chart: 0..6 = t c d a u v e, 7..20 = the constants of laurent.CONST).
A Laurent polynomial f is stored as beta^k f, beta the monomial of the bias code B (B = 16*(1 + 2^8 + 2^16),
beta = (tcd)^16, is M167's "bias 16 per depth"); `encode(f, depth=k)` does that.

This module also emulates the kernel checks exactly (`check_sum`, `check_deriv`), so a generator can refuse to
write a certificate the kernel would reject, and computes the meaning (`ev`) for tests.
"""
import math
from fractions import Fraction

LAUR = 3                                      # t, c, d: the variables with a bias
BIAS = 16                                     # bias per depth
B1 = sum(BIAS << (8 * i) for i in range(LAUR))  # the bias code at depth 1: (tcd)^16
CHUNK = 256


def digit(m, i):
    return (m >> (8 * i)) & 255


def code(ex, depth=1, bias=BIAS, laur=LAUR):
    """Exponent tuple (Laurent exponents allowed in the first `laur` places) -> code at the given depth."""
    m = 0
    for i, e in enumerate(ex):
        f = e + bias * depth if i < laur else e
        assert 0 <= f < 256, (ex, depth)
        m |= f << (8 * i)
    return m


def encode(p, depth=1):
    """Laurent dict {exponent tuple: Fraction} -> (scale s, sorted [(int, code)]) with p = list / s."""
    if not p:
        return 1, []
    s = math.lcm(*(Fraction(c).denominator for c in p.values()))
    terms = sorted(((int(c * s), code(ex, depth)) for ex, c in p.items()), key=lambda t: t[1])
    assert all(c * s == int(c * s) for c in p.values())
    return s, terms


def lit(terms):
    """Raw literals: no OfNat instance problems for the elaborator (M167 §1)."""
    def coef(c):
        return f"Int.ofNat (nat_lit {c})" if c >= 0 else f"Int.negSucc (nat_lit {-c - 1})"
    return "[" + ",\n    ".join(f"({coef(c)}, nat_lit {m})" for c, m in terms) + "]"


def lean_poly(name, terms, doc=None):
    """Lean declarations: chunks of at most CHUNK terms, and `name` their concatenation."""
    out, names = [], []
    for i in range(0, max(len(terms), 1), CHUNK):
        cn = f"{name}_{i // CHUNK}"
        names.append(cn)
        out.append(f"def {cn} : CPoly :=\n  {lit(terms[i:i + CHUNK])}")
    d = f"/-- {doc} ({len(terms)} terms). -/\n" if doc else ""
    out.append(f"{d}def {name} : CPoly := List.flatten [{', '.join(names)}]")
    return "\n\n".join(out)


# ------------------------------------------------------------------ exact emulation of the kernel checks
def add_terms(acc, terms, s=1):
    for c, m in terms:
        acc[m] = acc.get(m, 0) + s * c
        if acc[m] == 0:
            del acc[m]
    return acc


def or_all(p):
    r = 0
    for _, m in p:
        r |= m
    return r


def no_carry(a, b, n=256):
    """noCarry: true iff within n digits one of a, b runs out and every digit sum before is below 256."""
    for _ in range(n):
        if a == 0 or b == 0:
            return True
        if (a & 255) + (b & 255) >= 256:
            return False
        a >>= 8
        b >>= 8
    return a == 0 or b == 0


def check_sum(cs):
    """checkSum: every pair passes the carry check, and the sum of the products is zero."""
    if not all(no_carry(or_all(q), or_all(x)) for q, x in cs):
        return False
    acc = {}
    for q, x in cs:
        for c1, m1 in q:
            add_terms(acc, [(c1 * c2, m1 + m2) for c2, m2 in x])
    return not acc


def deriv_var(B, k, j, p):
    u = 256 ** j
    bj = (B // u) % 256
    b, sub = (0, u) if bj == 0 else (k * bj, 0)
    out = []
    for c, m in p:
        f = (m // u) % 256
        if f != b:
            out.append((c * (f - b), m - sub))
    return out


def deriv_d(B, k, comps, p):
    acc = {}
    for j, F in comps:
        dp = deriv_var(B, k, j, p)
        for c1, m1 in F:
            add_terms(acc, [(c1 * c2, m1 + m2) for c2, m2 in dp])
    return acc


def check_deriv(B, k, comps, P, Q):
    lo = 0
    for j, F in comps:
        if j < lo or not no_carry(or_all(P), or_all(F)):
            return False
        lo = j + 1
    acc = deriv_d(B, k, comps, P)
    add_terms(acc, Q, -1)
    return not acc


def drop_var(B, j):
    return B if digit(B, j) == 0 else B - 256 ** j


def ev(p, x):
    """The meaning: sum of c * prod x_i^digit_i (x a list of Fractions)."""
    tot = Fraction(0)
    for c, m in p:
        v = Fraction(c)
        i = 0
        while m:
            if m & 255:
                v *= Fraction(x[i]) ** (m & 255)
            m >>= 8
            i += 1
        tot += v
    return tot
