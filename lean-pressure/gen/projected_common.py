"""Helpers shared by the generators of X313's ending (gen/projected_*.py), M330: the Laurent polynomials of
X312/X313 as dicts, their packed codes (`CPoly`), the Lean literals and their parsing, and X313's lowering and
projection (swarm/X313/certificates.py `lower`, `project`), which the conversions, the pole step and the
evaluators share.
"""
from fractions import Fraction
from pathlib import Path
import math
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'swarm/X313'))
sys.path.insert(0, str(ROOT / 'swarm/X312'))
from projection import Project, Regular, io, redirect_stdout  # noqa: E402,F401
import certificates as x313  # noqa: E402
import eliminate  # noqa: E402
import sympy as sp  # noqa: E402

R, v, u = eliminate.R, eliminate.v, eliminate.u   # X312's chart R = A², v = ω/(AI), u = AI²

SHA = '736e4158f3aee1a1e3af0d1e01af3bd4f9d200b5833a2840c60352e07a3d5f9d'   # X313 certificates.py --json
DATA = ROOT / 'lean-pressure/QS/Data'
lower = x313.lower        # Regular(a), upper inputs erased, lower pivots (complete3, complete4)
project = x313.project    # Project(p) after forward(4): the regular tests L, B (and H)

# Laurent polynomials: dict exponent tuple -> Fraction over (A, w, I, V, R, v, u); A, w may be negative.
iA, iW, iI, iV, iR, iv, iu = range(7)
ZERO = (0,) * 7


def mono(**k):
    e = [0] * 7
    for n, z in k.items():
        e['A w I V R v u'.split().index(n)] = z
    return {tuple(e): Fraction(1)}


def add(p, q, c=1):
    r = dict(p)
    for m, z in q.items():
        r[m] = r.get(m, 0) + c * z
        if not r[m]:
            del r[m]
    return r


def mul(p, q):
    r = {}
    for m, a in p.items():
        for n, b in q.items():
            k = tuple(x + y for x, y in zip(m, n))
            r[k] = r.get(k, 0) + a * b
    return {m: z for m, z in r.items() if z}


def scale(p, c):
    return {m: z * c for m, z in p.items() if z * c}


def power(p, k, cache):
    key = (id(p), k)
    if key not in cache:
        cache[key] = {ZERO: Fraction(1)} if k == 0 else mul(power(p, k - 1, cache), p)
    return cache[key]


def subst(p, i, val):
    cache, r = {}, {}
    for m, z in p.items():
        rest = list(m)
        e = rest[i]
        rest[i] = 0
        assert e >= 0
        r = add(r, scale(mul({tuple(rest): Fraction(1)}, power(val, e, cache)), z))
    return r


def divide(p, i, val):
    """p = h·(x_i - val) + p(x_i = val); returns h, p(x_i = val). Requires exponents of x_i >= 0."""
    cache, h = {}, {}
    for m, z in p.items():
        rest = list(m)
        e = rest[i]
        rest[i] = 0
        assert e >= 0
        for t in range(e):
            k = list(rest)
            k[i] = t
            h = add(h, scale(mul({tuple(k): Fraction(1)}, power(val, e - 1 - t, cache)), z))
    return h, subst(p, i, val)


def from_flint(p, f):
    names = list(p.names)
    out = {}
    for mon, c in f.to_dict().items():
        e = {n: int(z) for n, z in zip(names, mon)}
        assert all(not z for n, z in e.items() if n not in ('A', 'Ai', 'om', 'omi', 'I2', 'V')), e
        k = (e['A'] - e['Ai'], e['om'] - e['omi'], e['I2'], e['V'], 0, 0, 0)
        out[k] = out.get(k, 0) + Fraction(int(c.p), int(c.q))
    return {m: z for m, z in out.items() if z}


def from_sympy(expr):
    poly = sp.Poly(sp.expand(expr), R, v, u, domain=sp.QQ)
    out = {}
    for (a, b, c), z in poly.terms():
        out[(0, 0, 0, 0, a, b, c)] = Fraction(int(z.p), int(z.q))
    return out


def ints(p):
    den = math.lcm(*(z.denominator for z in p.values())) if p else 1
    return den, {m: int(z * den) for m, z in p.items()}


def code(m, layout):
    """Layout 1: A, A⁻¹, ω, ω⁻¹, I, V. Layout 2: A, A⁻¹, ω, ω⁻¹, I, R, v, u."""
    a, w, i, V, r, vv, uu = m
    assert i >= 0
    e = [max(a, 0), max(-a, 0), max(w, 0), max(-w, 0), i]
    if layout == 1:
        assert r == vv == uu == 0
        e.append(V)
    else:
        assert V == 0
        e += [r, vv, uu]
    assert all(0 <= z < 256 for z in e)
    return sum(z * 256 ** j for j, z in enumerate(e))


def cpoly(p, layout):
    terms = {}
    for m, z in p.items():
        assert z.denominator == 1
        c = code(m, layout)
        terms[c] = terms.get(c, 0) + int(z)
    out = sorted((c, z) for c, z in terms.items() if z)
    for c, z in out:
        assert c < 2 ** 64 and (abs(z) < 2 ** 64 or abs(z) % 2 ** 64)
    return out


def reduced(p, layout):
    """Apply A·A⁻¹ = ω·ω⁻¹ = 1 (already done by the Laurent exponents) and return the CPoly."""
    return cpoly(p, layout)


def lean_lit(c):
    return f'Int.ofNat (nat_lit {c})' if c >= 0 else f'Int.negSucc (nat_lit {-c - 1})'


def lean_poly(terms):
    return '[' + ', '.join(f'({lean_lit(c)}, nat_lit {m})' for m, c in terms) + ']'


def parse_cpoly(text, name):
    m = re.search(rf'^def {name} : CPoly := (\[.*\])$', text, re.M)
    out = []
    for neg, c, code_ in re.findall(r'\(Int\.(ofNat|negSucc) \(nat_lit (\d+)\), nat_lit (\d+)\)', m.group(1)):
        out.append((int(code_), int(c) if neg == 'ofNat' else -int(c) - 1))
    return out


def to_laurent1(terms):
    """CPoly of layout 1 -> Laurent dict."""
    out = {}
    for c, z in terms:
        e = [c // 256 ** j % 256 for j in range(8)]
        assert not e[6] and not e[7] and c < 256 ** 6
        k = (e[0] - e[1], e[2] - e[3], e[4], e[5], 0, 0, 0)
        assert not (e[0] and e[1]) and not (e[2] and e[3])
        out[k] = out.get(k, 0) + Fraction(z)
    return {m: z for m, z in out.items() if z}
