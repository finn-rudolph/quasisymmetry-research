"""X312's conversion of the regular full-speed tests from (A, ω, I) to X313's certificate variables
(R, v, u) = (A², ω/(AI), AI²), as kernel data. From M279 (branch M279 at cabacb1), harvested by M330:
the regular L test `Lreg` is defined here (it was read from the 19π evaluator), and only the strip
factors that occur are written.

From the repository root, after gen/projected_cert.py:
  PYTHONDONTWRITEBYTECODE=1 swarm/sw run M330 -u lean-pressure/gen/projected_convert.py \
      scratch/M330/certificates.json

X312 eliminate.py `equations` and X313 certificates.py `full`: for branch b (V = 0, V = n(1-2AI²)/4 with
n = ω) and X = F, D, J, L (the r₃ residue y3, C₄₂[0] d4, the r₄ residue y4, and the regular L), substitute
V, map monomials to R, v, u (transform), strip powers of R, R-1, v, u and content (strip), and reduce by
the earlier inputs in grevlex (reduce_by). Each of the 2·4 conversions gives two `Step`s
(QS/Lib/CertStep.lean): a sum of products that vanishes modulo A·A⁻¹ = ω·ω⁻¹ = 1,

  V step:  s·raw - rawV - h·relV = 0                                  (variables A, A⁻¹, ω, ω⁻¹, I, V)
  convert: N·rawV + c·∏ fs·X' + ∑ q_Y·Y' + h_R·relR + h_u·relu + h_w·relw = 0   (A, A⁻¹, ω, ω⁻¹, I, R, v, u)

with X' the certificate input `in{b}X` of QS/Data/FullSpeedTestCert (R, v, u = x 5, x 6, x 7), Y' the
earlier inputs, fs powers of R, R-1, v, u, I (nonzero at a regular point), relV = V or 4V - ω(1-2AI²),
relR = R - A², relu = u - AI², relw = ω - vAI. raw L is `Lreg` = 172800·L, the evaluator's scale;
gen/projected_eval.py checks the 19π contraction against this `Lreg`.
"""
from fractions import Fraction
from pathlib import Path
import hashlib
import io
import json
import math
import re
import sys
import traceback
from contextlib import redirect_stdout

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'swarm/X313'))
sys.path.insert(0, str(ROOT / 'swarm/X312'))
from projection import Project, Regular  # noqa: E402
import eliminate  # noqa: E402
import sympy as sp  # noqa: E402

R, v, u = eliminate.R, eliminate.v, eliminate.u
SHA = '736e4158f3aee1a1e3af0d1e01af3bd4f9d200b5833a2840c60352e07a3d5f9d'
LSCALE = 172800   # the evaluator's scale D of X313's regular L (gen/projected_eval.py)
DATA = ROOT / 'lean-pressure/QS/Data'
OUT = DATA / 'FullSpeedTestConvert.lean'
NAMES = ['F', 'D', 'J', 'L']
OFF = 5     # certificate variables R, v, u = x 5, x 6, x 7 (QS/Data/FullSpeedTestCert)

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


def lower():
    p = Regular(1)
    for k in p.source:
        if k.startswith('g') or k in ('I6', 'j4', 'a2', 'b2', 'a4', 'b4'):
            p.source[k] = p.O
    with redirect_stdout(io.StringIO()):
        p.complete3()
        p.complete4()
    return p


def top(p):
    p.forward(4)
    t = Project(p)
    t.sources(False)
    t.shapes(False)
    return t.contract()['L']


def strip_rec(expr):
    """eliminate.strip with its factors: expr = content · R^a (R-1)^b v^c u^d · result."""
    z = sp.Poly(sp.expand(expr), R, v, u, domain=sp.QQ)
    counts = []
    for term in (R, R - 1, v, u):
        h = sp.Poly(term, R, v, u, domain=sp.QQ)
        k = 0
        while True:
            q, rem = z.div(h)
            if rem:
                break
            z = q
            k += 1
        counts.append(k)
    res = z.primitive()[1].as_expr()
    assert res == eliminate.strip(expr)
    cont = sp.cancel(z.as_expr() / res)
    assert cont.is_Rational and cont != 0
    unit = cont * R ** counts[0] * (R - 1) ** counts[1] * v ** counts[2] * u ** counts[3]
    assert sp.expand(expr - unit * res) == 0
    return Fraction(int(cont.p), int(cont.q)), counts, res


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


def main():
    payload = Path(sys.argv[1]).read_bytes()
    assert hashlib.sha256(payload).hexdigest() == SHA
    cert = json.loads(payload)
    p = lower()
    raws = {'F': p.y3, 'D': p.d4, 'J': p.y4}
    raws = {k: from_flint(p, f) for k, f in raws.items()}
    p.top = top(p)          # as X313 certificates.full
    L = from_flint(p, p.top)
    # Lreg = 172800·L, the scale of the 19π evaluator (its weights' common denominator, a multiple of
    # L's own denominator 360), kept so that every table equals M279's reviewed data.
    dL, _ = ints(L)
    assert LSCALE % dL == 0, dL
    Lreg = scale(L, LSCALE)
    assert ints(Lreg)[0] == 1
    print('Lreg =', LSCALE, '· L,', len(Lreg), 'terms')
    rawint = {}
    for k in 'FDJ':
        d, pi = ints(raws[k])
        rawint[k] = {m: Fraction(z) for m, z in pi.items()}
    rawint['L'] = Lreg
    om = mono(w=1)
    A1 = mono(A=1)
    I1 = mono(I=1)
    vals = [{}, scale(add(om, scale(mul(mul(A1, om), mul(I1, I1)), 2), -1), Fraction(1, 4))]   # ω(1-2AI²)/4
    # relV: V (b = 0) and 4V - ω + 2AωI² (b = 1); its zero is V = vals[b].
    relV = [mono(V=1), add(scale(mono(V=1), 4), scale(add(om, scale(mul(mul(A1, om), mul(I1, I1)), 2), -1), -1))]
    relR = add(mono(R=1), mono(A=2), -1)
    relu = add(mono(u=1), mono(A=1, I=2), -1)
    relw = add(mono(w=1), mono(A=1, I=1, v=1), -1)
    facs = {'fR': mono(R=1), 'fR1': add(mono(R=1), {ZERO: Fraction(1)}, -1), 'fv': mono(v=1), 'fu': mono(u=1),
            'fI': mono(I=1)}
    out_defs, steps = [], []
    for b in (0, 1):
        fam = cert[f'full-{b}']
        reference = list(eliminate_reference(p, b))
        prior = []          # (name, sympy expr, Laurent in R v u)
        for X in NAMES:
            raw = rawint[X]
            # V step: s·raw = rawV + h·relV, rawV = s·raw(V = val).
            h, rawV = divide(raw, iV, vals[b]) if b else divide(raw, iV, {})
            degV = max((m[iV] for m in raw), default=0)
            s = 4 ** degV if b else 1
            rawV, h = scale(rawV, s), scale(h, s)
            if b:
                h = scale(h, Fraction(1, 4))        # (V - val) = relV / 4
            assert add(add(scale(raw, s), rawV, -1), mul(h, relV[b]), -1) == {}
            dV, _ = ints(rawV)
            assert dV == 1 and ints(h)[0] == 1, (X, dV, ints(h)[0])
            # transform: rawV = A^α ω^β I^γ · T(R = A², v = ω/(AI), u = AI²), as eliminate.transform.
            keys = {}
            for (i, j, l, V, _, _, _), z in rawV.items():
                assert V == 0
                keys[(2 * i + j - l, j, j + l)] = z
            a0, b0, c0 = (min(k) for k in zip(*keys))
            assert all((i - a0) % 4 == (j - c0) % 2 == 0 for i, _, j in keys)
            T = sum(sp.Rational(z.numerator, z.denominator) * R ** ((i - a0) // 4) * v ** (h_ - b0) *
                    u ** ((j - c0) // 2) for (i, h_, j), z in keys.items())
            assert (a0 + c0 - 2 * b0) % 2 == 0
            alpha, beta, gamma = (a0 + c0 - 2 * b0) // 2, b0, c0 - b0
            cont0, counts0, Xt = strip_rec(T)
            # reduce_by
            if prior:
                qs, r = sp.reduced(Xt, [e for _, e, _, _ in prior], R, v, u, order='grevlex', domain=sp.QQ)
            else:
                qs, r = [], Xt
            cont1, counts1, Xp = strip_rec(r)
            assert sp.expand(Xt - r - sum(q * e for q, (_, e, _, _) in zip(qs, prior))) == 0
            assert sp.Poly(Xp, R, v, u) == reference[len(prior)], (b, X)
            # the certificate input (integer, from the JSON): Xp = κ · in
            fin = {(0, 0, 0, 0) + tuple(row[:-1]): Fraction(int(row[-1])) for row in fam['inputs'][len(prior)]}
            XpL = from_sympy(Xp)
            (mk, zk), = list(fin.items())[:1]
            kappa = XpL[mk] / zk
            assert add(XpL, scale(fin, kappa), -1) == {}
            # rawV = A^α ω^β I^γ · T|subst, T = unit0·Xt, Xt = Σ q_Y Y + r, r = unit1·Xp, Xp = κ·in,
            # unit_i = cont_i R^a (R-1)^b v^c u^d (counts_i).
            mono_shift = mono(A=-alpha, w=-beta) if gamma >= 0 else mono(A=-alpha, w=-beta, I=-gamma)
            Ipow = max(gamma, 0)
            # N·rawV = I^Ipow·(unit0 (Σ q_Y Y + unit1 κ in)) after substitution; N = A^-α ω^-β I^max(-γ,0).
            cnt = [x + y for x, y in zip(counts0, counts1)]
            fs = ['fR1'] * cnt[1] + ['fR'] * cnt[0] + ['fv'] * cnt[2] + ['fu'] * cnt[3] + ['fI'] * Ipow
            fprod = {ZERO: Fraction(1)}
            for f in fs:
                fprod = mul(fprod, facs[f])
            const_ = cont0 * cont1 * kappa
            u0 = from_sympy(cont0 * R ** counts0[0] * (R - 1) ** counts0[1] * v ** counts0[2] * u ** counts0[3])
            lhs = mul(mono_shift, rawV)
            rhs_main = scale(mul(fprod, fin), const_)
            rhs_q = [(Y, scale(mul(mul(u0, from_sympy(q)), {(0, 0, Ipow, 0, 0, 0, 0): Fraction(1)}), kY))
                     for q, (Y, _, kY, _) in zip(qs, prior)]
            Yin = {Y: f_ for Y, _, _, f_ in prior}
            E = add(lhs, rhs_main, -1)
            for Y, q in rhs_q:
                E = add(E, mul(q, Yin[Y]), -1)
            # E vanishes at R = A², u = AI², ω = vAI: E = hR relR + hu relu + hw relw.
            hR, E1 = divide(E, iR, mono(A=2))
            hu, E2 = divide(E1, iu, mono(A=1, I=2))
            mw = max(0, -min((m[iW] for m in E2), default=0))
            hw, E3 = divide(mul(E2, mono(w=mw)), iW, mono(A=1, I=1, v=1))
            assert E3 == {}, (b, X, len(E3))
            hw = mul(hw, mono(w=-mw))
            check = add(add(add(E, mul(hR, relR), -1), mul(hu, relu), -1), mul(hw, relw), -1)
            assert check == {}
            # Clear denominators of the whole identity.
            parts = [lhs, {ZERO: const_}] + [q for _, q in rhs_q] + [hR, hu, hw]
            den = math.lcm(*(ints(x)[0] for x in parts))
            name = f'{X}{b}'
            Nc = cpoly(scale(mono_shift, den), 2)
            rest = [(cpoly(scale(q, -den), 2), f'liftP 5 in{b}{Y}') for Y, q in rhs_q if q]
            rest += [(cpoly(scale(hR, -den), 2), 'relR'), (cpoly(scale(hu, -den), 2), 'relu'),
                     (cpoly(scale(hw, -den), 2), 'relw')]
            cc = -const_ * den
            assert cc.denominator == 1
            steps.append(dict(name=name, b=b, X=X, s=s, h=cpoly(scale(h, -1), 1), rawV=cpoly(rawV, 1),
                              N=Nc, c=int(cc), fs=fs, rest=rest, counts=(counts0, counts1), Ipow=Ipow,
                              raw='Lreg' if X == 'L' else f'raw{X}'))
            print(name, 'raw', len(raw), 'rawV', len(rawV), 's', s, 'shift', (alpha, beta, gamma),
                  'strip', counts0, counts1, 'fs', fs, 'c', int(cc), 'den', den, 'q', [len(q) for _, q in rhs_q],
                  'hR hu hw', len(hR), len(hu), len(hw), flush=True)
            prior.append((X, Xp, kappa, fin))
    emit(rawint, steps, relV, relR, relu, relw)


def eliminate_reference(p, b):
    """X313 certificates.full / X312 eliminate.equations, the lowered inputs of branch b."""
    out = []
    for h in eliminate.equations(p, b):
        out.append(eliminate.reduce_by(h, out))
    return [sp.Poly(r, R, v, u) for r in out]


def emit(rawint, steps, relV, relR, relu, relw):
    out = ['module', '', 'public import QS.Data.FullSpeedTestCert', 'public import QS.Lib.CertStep', '',
           '/-! Generated by gen/projected_convert.py. X312 eliminate.py, for 23F: the regular full-speed',
           'tests F, D, J (y3, d4, y4 of X312 regular.py) and `Lreg` = 172800·L (X313 projection.py, regular L)',
           'in A = x 0, A⁻¹ = x 1, ω = x 2, ω⁻¹ = x 3, I = x 4, V = x 5, and their conversion to the certificate',
           'inputs `in{b}X` of `FullSpeedTestCert`, lifted by `liftP 5` to R = x 5, v = x 6, u = x 7 (R = A²,',
           'v = ω/(AI), u = AI²). Per branch b and input X:',
           '`v{X}{b}` substitutes V (relV0 = V, relV1 = 4V - ω(1 - 2AI²)), `c{X}{b}` maps to R, v, u, strips',
           'and reduces by the earlier inputs. Each is a `Step` whose products sum to zero. -/', '',
           '@[expose] public section', '', 'namespace QS.FullSpeed', '',
           'open QS.Cert QS.Products', '', '-- Generated tables: the linters check nothing here and cost seconds on large files (M330).', 'set_option linter.all false', '', 'noncomputable section', '']
    for k in 'FDJ':
        out.append(f'def raw{k} : CPoly := {lean_poly(cpoly(rawint[k], 1))}')
    out.append(f'def Lreg : CPoly := {lean_poly(cpoly(rawint["L"], 1))}')
    one = [(0, 1)]
    # Small polynomials with codes written as splits a + 256 ^ j * b (QS.Products.mono_split).
    out += ['', '/-- V. -/', 'def relV0 : CPoly := [(1, 0 + 256 ^ 5 * 1)]',
            '/-- 4V - ω + 2AωI². -/',
            'def relV1 : CPoly := [(4, 0 + 256 ^ 5 * 1), (-1, 0 + 256 ^ 2 * 1), (2, 1 + 256 ^ 2 * (1 + 256 ^ 2 * 2))]',
            '/-- R - A². -/', 'def relR : CPoly := [(1, 0 + 256 ^ 5 * 1), (-1, 2)]',
            '/-- u - AI². -/', 'def relu : CPoly := [(1, 0 + 256 ^ 7 * 1), (-1, 1 + 256 ^ 4 * 2)]',
            '/-- ω - vAI. -/', 'def relw : CPoly := [(1, 0 + 256 ^ 2 * 1), (-1, 1 + 256 ^ 4 * (1 + 256 ^ 2 * 1))]',
            ]
    # the strip factors that occur (M279 wrote all five; only I does)
    used = {f for st in steps for f in st['fs']}
    fdefs = {'fR': 'def fR : CPoly := [(1, 0 + 256 ^ 5 * 1)]', 'fR1': 'def fR1 : CPoly := [(-1, 0), (1, 0 + 256 ^ 5 * 1)]',
             'fv': 'def fv : CPoly := [(1, 0 + 256 ^ 6 * 1)]', 'fu': 'def fu : CPoly := [(1, 0 + 256 ^ 7 * 1)]',
             'fI': '/-- I. -/\ndef fI : CPoly := [(1, 0 + 256 ^ 4 * 1)]'}
    out += [fdefs[f] for f in ('fR', 'fR1', 'fv', 'fu', 'fI') if f in used] + ['']
    # the same codes, checked against the Laurent forms used above
    assert cpoly(relV[0], 1) == [(256 ** 5, 1)]
    assert cpoly(relV[1], 1) == sorted([(256 ** 5, 4), (256 ** 2, -1), (1 + 256 ** 2 * (1 + 256 ** 2 * 2), 2)])
    assert cpoly(relR, 2) == sorted([(256 ** 5, 1), (2, -1)])
    assert cpoly(relu, 2) == sorted([(256 ** 7, 1), (1 + 256 ** 4 * 2, -1)])
    assert cpoly(relw, 2) == sorted([(256 ** 2, 1), (1 + 256 ** 4 * (1 + 256 ** 2), -1)])
    for st in steps:
        n, b, X = st['name'], st['b'], st['X']
        out += [f'def raw{X}{b}V : CPoly := {lean_poly(st["rawV"])}',
                f'def hV{X}{b} : CPoly := {lean_poly(st["h"])}', '',
                f'/-- {st["s"]}·{st["raw"]} - raw{X}{b}V - hV{X}{b}·relV{b} = 0. -/',
                f'def v{X}{b} : Step where',
                f'  N := {lean_poly([(0, st["s"])])}', f'  raw := {st["raw"]}', f'  c := {lean_poly([(0, -1)])}',
                f'  fs := []', f'  out := raw{X}{b}V', f'  rest := [(hV{X}{b}, relV{b})]', '',
                f'theorem v{X}{b}_check : checkProducts v{X}{b}.ts [] = true := by', '  decide +kernel', '',
                f'theorem v{X}{b}_below : below 5 raw{X}{b}V = true := by', '  decide +kernel', '']
        rest_defs, rest_items = [], []
        for j, (q, z) in enumerate(st['rest']):
            rest_defs.append(f'def q{X}{b}_{j} : CPoly := {lean_poly(q)}')
            rest_items.append(f'(q{X}{b}_{j}, {z})')
        out += rest_defs + ['', f'/-- strip exponents {st["counts"]}, I power {st["Ipow"]}. -/',
                            f'def c{X}{b} : Step where', f'  N := {lean_poly(st["N"])}', f'  raw := raw{X}{b}V',
                            f'  c := {lean_poly([(0, st["c"])])}', f'  fs := [{", ".join(st["fs"])}]',
                            f'  out := liftP 5 in{b}{X}', f'  rest := [{", ".join(rest_items)}]', '',
                            f'theorem c{X}{b}_check : checkProducts c{X}{b}.ts [] = true := by', '  decide +kernel', '']
    out += ['end', '', 'end QS.FullSpeed', '']
    OUT.write_text('\n'.join(out))
    data = OUT.read_bytes()
    print(OUT.name, 'bytes', len(data), 'sha256', hashlib.sha256(data).hexdigest())


if __name__ == '__main__':
    try:
        if not __debug__:
            raise RuntimeError('Run with assertions enabled')
        main()
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
