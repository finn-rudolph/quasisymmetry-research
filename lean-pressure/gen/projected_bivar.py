"""The elimination shared by the 23H and 26C conversions (gen/projected_half_convert.py,
gen/projected_third_convert.py), M330 after swarm/M330/REVIEW_1.md item 2: X313 certificates.py `bivar`
as one `Step` per input, with a single-monomial multiplier of the raw input.

Both families have relr = e(I - v) and relB = d(ω²S - λ):

  23H  v = ω(r + A)     e, d, λ = 1, 1, 2      S = A(r² + 13) - 10r
  26C  v = ω(r + A/3)   e, d, λ = 3, 4, 27/4   S = 9Ar² + A - 18r

With raw = h·(I - v) + raw(v), the unit shift M = A^-a ω^-b, M·raw(v) = Σ_{i≤m} c_i ω^{2i} (c_i in A, r)
and T = λω⁻², the multiplier N = M·T^m is one monomial, and with

  q_r = -N·h/e,   q_B = (1/(dω²)) Σ_{i<m} c_i λ^i Σ_{k<m-i} S^{m-i-1-k} T^k

N·raw + q_r·relr + q_B·relB = Σ_i c_i λ^i S^{m-i}, X313's ω² = λ/S, since S - T = relB/(dω²). No factor
A, A ± 1, S strips off (asserted): that sum is a rational multiple of X313's input, and of the certificate
input X'. The A-copy relA = A' - A moves X' to A' = x 5; the identity is cleared of denominators and
divided by its integer content. Tuple slots: A' in slot R (x 5), r in slot v (x 6).
"""
from fractions import Fraction
from pathlib import Path
import math
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from projected_common import sp, ZERO, iA, iW, iI, iV, iR, iv, iu, mono, add, mul, scale, divide, ints, cpoly  # noqa: E402

iAp, ir = iR, iv        # tuple slots of A' and r (layout 2: x 5, x 6)
As, rs = sp.symbols('A r')


def to_sym(d):
    """Laurent dict in A, r only -> sympy expression."""
    out = 0
    for m, z in d.items():
        assert m[iW] == m[iI] == m[iV] == m[iAp] == m[iu] == 0, m
        out += sp.Rational(z.numerator, z.denominator) * As ** m[iA] * rs ** m[ir]
    return sp.expand(out)


def from_sym(expr):
    poly = sp.Poly(sp.expand(expr), As, rs, domain=sp.QQ)
    out = {}
    for (a, b), z in poly.terms():
        k = [0] * 7
        k[iA], k[ir] = a, b
        out[tuple(k)] = Fraction(int(z.p), int(z.q))
    return out


def ratio(p, q):
    """κ with p = κ·q (asserted)."""
    (mk, zk), = list(q.items())[:1]
    kappa = p.get(mk, Fraction(0)) / zk
    assert kappa and add(p, scale(q, kappa), -1) == {}
    return kappa


def cert_input(rows):
    """A certificate input (rows a, b, coefficient for A^a r^b) as a Laurent dict in A, r."""
    fin = {}
    for row in rows:
        k = [0] * 7
        k[iA], k[ir] = row[0], row[1]
        fin[tuple(k)] = Fraction(int(row[2]))
    return fin


def strip_counts(p, S):
    """Exponents of the factors A, A - 1, A + 1, S of p (X313 bivar strips them)."""
    k = sp.Poly(to_sym(p), As, rs, domain=sp.QQ)
    counts = []
    for g in [As, As - 1, As + 1, to_sym(S)]:
        h = sp.Poly(g, As, rs, domain=sp.QQ)
        n = 0
        while k.rem(h).is_zero:
            k = k.exquo(h)
            n += 1
        counts.append(n)
    return counts


def relations(val, e, d, lam, S):
    """relA = A' - A, relr = e(I - v), relB = d(ω²S - λ)."""
    relA = add(mono(R=1), mono(A=1), -1)
    relr = scale(add(mono(I=1), val, -1), e)
    relB = scale(add(mul(mono(w=2), S), {ZERO: lam}, -1), d)
    return relA, relr, relB


def step(raw, val, e, d, lam, S, fin, reference):
    """The `Step` N·raw + c·X'(A', r) + Σ q·rel = 0 for one integer input `raw` (A, ω, I) with X' = `fin`
    (A, r) and X313's input `reference` (a sympy Poly in A, r)."""
    relA, relr, relB = relations(val, e, d, lam, S)
    assert all(m[iV] == 0 for m in raw) and ints(raw)[0] == 1
    h, rv = divide(raw, iI, val)                     # raw = h·(I - v) + raw(v)
    a = min(m[iA] for m in rv)
    b = min(m[iW] for m in rv)
    d1 = mul(rv, mono(A=-a, w=-b))                   # M·raw(v), M = A^-a ω^-b
    assert all(m[iW] % 2 == 0 and m[iW] >= 0 for m in d1)
    m_ = max(m[iW] for m in d1) // 2
    c = {}                                           # M·raw(v) = Σ_i c_i ω^{2i}
    for mo, z in d1.items():
        k = list(mo)
        i = k[iW] // 2
        k[iW] = 0
        c[i] = add(c.get(i, {}), {tuple(k): z})
    one = {ZERO: Fraction(1)}
    Spow, Tpow = [one], [one]
    T = scale(mono(w=-2), lam)
    for _ in range(m_):
        Spow.append(mul(Spow[-1], S))
        Tpow.append(mul(Tpow[-1], T))
    target = {}
    for i, ci in c.items():
        target = add(target, scale(mul(ci, Spow[m_ - i]), lam ** i))
    N = mul(mono(A=-a, w=-b - 2 * m_), {ZERO: lam ** m_})
    qr = scale(mul(N, h), Fraction(-1, e))
    qB = {}
    for i, ci in c.items():
        inner = {}
        for k in range(m_ - i):
            inner = add(inner, mul(Spow[m_ - i - 1 - k], Tpow[k]))
        qB = add(qB, scale(mul(ci, inner), lam ** i))
    qB = mul(qB, scale(mono(w=-2), Fraction(1, d)))
    lhs = add(add(mul(N, raw), mul(qr, relr)), mul(qB, relB))
    assert lhs == target
    # No strip factor: the target is a multiple of X313's input and of the certificate input.
    assert strip_counts(target, S) == [0, 0, 0, 0]
    const_ = ratio(target, fin)
    ratio(from_sym(reference.as_expr()), fin)
    # The A-copy: target - const·X'(A') = hA·relA.
    finS = {}
    for mo, z in fin.items():
        k = list(mo)
        k[iAp], k[iA] = k[iA], 0
        finS[tuple(k)] = z
    E0 = add(target, scale(finS, const_), -1)
    hA, E1 = divide(E0, iAp, mono(A=1))
    assert E1 == {}
    rest = [scale(hA, -1), qr, qB]
    assert add(add(lhs, scale(finS, -const_)), mul(rest[0], relA)) == {}
    # Clear denominators, then divide by the integer content.
    parts = [N, {ZERO: const_}] + rest
    den = math.lcm(*(ints(x)[0] for x in parts))
    g = math.gcd(*(int(z * den) for x in parts for z in x.values()))
    sc = Fraction(den, g)
    cc = -const_ * sc
    assert cc.denominator == 1
    out = dict(N=cpoly(scale(N, sc), 2), c=int(cc), fs=[],
               rest=[(cpoly(scale(q, sc), 2), z) for q, z in zip(rest, ('relA', 'relr', 'relB'))],
               deg=2 * m_, shift=(a, b))
    out['terms'] = len(out['N']) + sum(len(q) for q, _ in out['rest'])
    print('raw', len(raw), 'deg ω', 2 * m_, 'shift', (a, b), 'c', out['c'], 'den', den, 'content', g,
          'N', out['N'], 'hA qr qB', *(len(q) for q, _ in out['rest']), 'integer terms', out['terms'],
          flush=True)
    return out


def step_doc(st):
    return (f'/-- ω-degree {st["deg"]}, unit shift {st["shift"]}; N is one monomial, no strip factor '
            f'(gen/projected_bivar.py). -/')
