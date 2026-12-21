"""X313's half-speed conversion (certificates.py `half`, `bivar`) as kernel data. From M279 (branch M279
at cabacb1), harvested by M330: the regular B test `Breg` = 1440·B (X313 projection.py) is defined here (it
was read from the 19π evaluator), and only the strip factors that occur are written (none do).

From the repository root, after gen/projected_cert.py:
  PYTHONDONTWRITEBYTECODE=1 swarm/sw run M330 -u lean-pressure/gen/projected_half_convert.py \
      scratch/M330/certificates.json

Inputs Q = Q₃[0], M = 3ωC₄₂[0] - 2A Q₄[-1], P = j₂ Q₄[-1]|_{V=0} of X312 Regular(2) after its lower pivots,
in A = x 0, A⁻¹ = x 1, ω = x 2, ω⁻¹ = x 3, I = x 4. With r = I/ω - A and B = 0, i.e. ω² S = 2 for
S = A(r² + 13) - 10r, X313 substitutes I = ω(r + A), divides out units, replaces ω² by 2/S, strips A, A ± 1,
S and content. Each input X gives one `Step` (QS/Lib/CertStep.lean):

  N·raw + c·∏ fs·X' + h_A·relA + h_r·relr + h_B·relB = 0   (A, A⁻¹, ω, ω⁻¹, I, A' = x 5, r = x 6)

with X' = `liftP 5 inHX` of QS/Data/HalfSpeedTestCert (A, r = x 0, x 1 moved to x 5, x 6), relA = A' - A,
relr = I - ωr - ωA, relB = ω²(Ar² + 13A - 10r) - 2, fs powers of A, A - 1, A + 1, S.
"""
from fractions import Fraction
from pathlib import Path
import hashlib
import io
import json
import math
import sys
import traceback
from contextlib import redirect_stdout

sys.path.insert(0, str(Path(__file__).resolve().parent))
import projected_convert as pc  # noqa: E402
from projected_convert import (add, mul, scale, mono, divide, ints, cpoly, from_flint, lean_poly,  # noqa: E402
                               ZERO, iA, iW, iI)
import sympy as sp  # noqa: E402

iAp, ir = 4, 5          # tuple slots of A' and r (layout 2: x 5, x 6)
SHA = pc.SHA
OUT = pc.DATA / 'HalfSpeedTestConvert.lean'
BSCALE = 1440   # the evaluator's scale D of X313's regular B (gen/projected_eval.py)
NAMES = ['Q', 'M', 'P']
As, rs = sp.symbols('A r')


def lower2():
    p = pc.Regular(2)
    for k in p.source:
        if k.startswith('g') or k in ('I6', 'j4', 'a2', 'b2', 'a4', 'b4'):
            p.source[k] = p.O
    with redirect_stdout(io.StringIO()):
        p.complete3()
        p.complete4()
    return p


def regular_B():
    """X313's regular half-speed B (projection.py `Project`, as gen/projected_eval.py `reference`)."""
    p = lower2()
    p.forward(4)
    t = pc.Project(p)
    t.sources(False)
    t.shapes(False)
    return from_flint(p, t.contract()['B'])


def raw_inputs(p):
    """X313 certificates.half: the three inputs (flint)."""
    q = p.ku(p.data['Q4'], -1)
    c = p.ku(p.data['C42'], 0)
    assert p.d(q, 'V') == -8 * p.om / 5 and p.d(c, 'V') == -16 * p.A / 15
    return [p.ku(p.data['Q3'], 0), 3 * p.om * c - 2 * p.A * q, p.source['j2'] * p.cut(q, 'V')]


def to_sym(d):
    """Laurent dict in A, r only -> sympy expression."""
    out = 0
    for m, z in d.items():
        assert m[iW] == m[iI] == m[3] == m[iAp] == m[6] == 0, m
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


def main():
    payload = Path(sys.argv[1]).read_bytes()
    assert hashlib.sha256(payload).hexdigest() == SHA
    cert = json.loads(payload)['half']
    p = lower2()
    S = add(add(mono(A=1, v=2), scale(mono(A=1), 13)), scale(mono(v=1), -10))      # A r² + 13A - 10r (r in slot v)
    relA = add(mono(R=1), mono(A=1), -1)
    relr = add(add(mono(I=1), mono(w=1, v=1), -1), mono(A=1, w=1), -1)
    relB = add(mul(mono(w=2), S), {ZERO: Fraction(2)}, -1)
    facs = {'fA': mono(A=1), 'fAm': add(mono(A=1), {ZERO: Fraction(1)}, -1),
            'fAp': add(mono(A=1), {ZERO: Fraction(1)}), 'fS': S}
    reference = __import__('certificates').half()
    steps, raws = [], {}
    for j, (X, f) in enumerate(zip(NAMES, raw_inputs(p))):
        raw = from_flint(p, f)
        assert all(m[3] == 0 for m in raw)           # no V
        den0, ri = ints(raw)
        raw = {m: Fraction(z) for m, z in ri.items()}
        raws[X] = raw
        # I = ω(r + A)
        hI, d = divide(raw, iI, add(mono(w=1, v=1), mono(A=1, w=1)))
        a = min(m[iA] for m in d)
        b = min(m[iW] for m in d)
        d1 = mul(d, mono(A=-a, w=-b))
        assert all(m[iW] % 2 == 0 and m[iW] >= 0 for m in d1)
        deg = max(m[iW] for m in d1)
        assert deg % 2 == 0
        Spow = {}
        def spow(k):
            if k not in Spow:
                Spow[k] = {ZERO: Fraction(1)} if k == 0 else mul(spow(k - 1), S)
            return Spow[k]
        # d1 = Σ_i c_i ω^i;  d2 = Σ_i c_i 2^{i/2} S^{(deg-i)/2};  S^{deg/2} d1 - d2 = hB·relB
        groups = {}
        for m, z in d1.items():
            k = list(m)
            i = k[iW]
            k[iW] = 0
            groups.setdefault(i, {})
            groups[i] = add(groups[i], {tuple(k): z})
        d2, hB = {}, {}
        w2S = mul(mono(w=2), S)
        for i, cpart in groups.items():
            jj = i // 2
            d2 = add(d2, scale(mul(cpart, spow(deg // 2 - jj)), 2 ** jj))
            inner = {}
            for t in range(jj):
                term = {ZERO: Fraction(2 ** (jj - 1 - t))}
                for _ in range(t):
                    term = mul(term, w2S)
                inner = add(inner, term)
            hB = add(hB, mul(mul(cpart, spow(deg // 2 - jj)), inner))
        # strip A, A-1, A+1, S and content (X313 bivar)
        k = sp.Poly(to_sym(d2), As, rs, domain=sp.QQ)
        Ssym = to_sym(S)
        counts = []
        for g in [As, As - 1, As + 1, Ssym]:
            h = sp.Poly(g, As, rs, domain=sp.QQ)
            n = 0
            while k.rem(h).is_zero:
                k = k.exquo(h)
                n += 1
            counts.append(n)
        Xp = k.primitive()[1]
        assert Xp == reference[j], X
        fin = {}
        for row in cert['inputs'][j]:
            kk = [0] * 7
            kk[iA], kk[ir] = row[0], row[1]
            fin[tuple(kk)] = Fraction(int(row[2]))
        XpL = from_sym(Xp.as_expr())
        (mk, zk), = list(fin.items())[:1]
        kappa = XpL[mk] / zk
        assert add(XpL, scale(fin, kappa), -1) == {}
        fs = ['fA'] * counts[0] + ['fAm'] * counts[1] + ['fAp'] * counts[2] + ['fS'] * counts[3]
        fprod = {ZERO: Fraction(1)}
        for g in fs:
            fprod = mul(fprod, facs[g])
        cont = Fraction(*map(int, sp.fraction(sp.cancel(sp.expand(to_sym(d2)) / sp.expand(to_sym(fprod) * Xp.as_expr())))))
        assert add(d2, scale(mul(fprod, XpL), cont), -1) == {}
        const_ = cont * kappa
        # identity with X' in (A', r):  N·raw - const·F·X'(A', r) = hA relA + hI' relr + hB relB
        N = mul(spow(deg // 2), mono(A=-a, w=-b))
        finS = {}
        for m, z in fin.items():
            kk = list(m)
            kk[iAp], kk[iA] = kk[iA], 0
            finS[tuple(kk)] = z
        E0 = add(mul(N, raw), scale(mul(fprod, finS), const_), -1)
        hA, E1 = divide(E0, iAp, mono(A=1))
        hr, E2 = divide(E1, iI, add(mono(w=1, v=1), mono(A=1, w=1)))
        assert add(E2, mul(hB, relB), -1) == {}, X
        check = add(add(add(E0, mul(hA, relA), -1), mul(hr, relr), -1), mul(hB, relB), -1)
        assert check == {}
        parts = [N, {ZERO: const_}, hA, hr, hB]
        den = math.lcm(*(ints(x)[0] for x in parts))
        steps.append(dict(X=X, N=cpoly(scale(N, den), 2), c=int(-const_ * den), fs=fs,
                          rest=[(cpoly(scale(hA, -den), 2), 'relA'), (cpoly(scale(hr, -den), 2), 'relr'),
                                (cpoly(scale(hB, -den), 2), 'relB')], counts=counts, deg=deg, shift=(a, b)))
        assert (-const_ * den).denominator == 1
        print(X, 'raw', len(raw), 'deg ω', deg, 'shift', (a, b), 'strip', counts, 'c', int(-const_ * den),
              'den', den, 'N', len(N), 'hA hr hB', len(hA), len(hr), len(hB), flush=True)
    B = regular_B()
    dB, _ = ints(B)
    assert BSCALE % dB == 0, dB
    Breg = scale(B, BSCALE)
    assert ints(Breg)[0] == 1 and all(m[3] == 0 for m in Breg)
    print('Breg =', BSCALE, '· B,', len(Breg), 'terms')
    used = {g for st in steps for g in st['fs']}
    emit(raws, Breg, steps, relA, relr, relB, {k: f for k, f in facs.items() if k in used})


def emit(raws, Breg, steps, relA, relr, relB, facs):
    out = ['module', '', 'public import QS.Data.HalfSpeedTestCert', 'public import QS.Lib.CertStep', '',
           '/-! Generated by gen/projected_half_convert.py. X313 certificates.py `half`, for 23H: the',
           'half-speed inputs Q = Q₃[0], M = 3ωC₄₂[0] - 2AQ₄[-1], P = j₂Q₄[-1]|_{V=0} of X312 Regular(2) and',
           '`Breg` = 1440·B (X313 projection.py, regular B) in A = x 0, A⁻¹ = x 1, ω = x 2, ω⁻¹ = x 3, I = x 4,',
           'and the conversion `c{X}` of Q, M, P to the certificate inputs `inH{X}` of `HalfSpeedTestCert`,',
           'lifted by `liftP 5` to A\' = x 5, r = x 6 (r = I/ω - A), using relA = A\' - A, relr = I - ωr - ωA',
           'and relB = ω²(Ar² + 13A - 10r) - 2 (B = 0). -/', '',
           '@[expose] public section', '', 'namespace QS.HalfSpeed', '',
           'open QS.Cert QS.Products', '', '-- Generated tables: the linters check nothing here and cost seconds on large files (M330).', 'set_option linter.all false', '', 'noncomputable section', '']
    for X in NAMES:
        out.append(f'def raw{X} : CPoly := {lean_poly(cpoly(raws[X], 1))}')
    out.append(f'def Breg : CPoly := {lean_poly(cpoly(Breg, 1))}')
    out += ['', f'def relA : CPoly := {lean_poly(cpoly(relA, 2))}', f'def relr : CPoly := {lean_poly(cpoly(relr, 2))}',
            f'def relB : CPoly := {lean_poly(cpoly(relB, 2))}']
    for name, f in facs.items():
        out.append(f'def {name} : CPoly := {lean_poly(cpoly(f, 2))}')
    out.append('')
    for st in steps:
        X = st['X']
        items = []
        for j, (q, z) in enumerate(st['rest']):
            out.append(f'def q{X}_{j} : CPoly := {lean_poly(q)}')
            items.append(f'(q{X}_{j}, {z})')
        out += ['', f'/-- ω-degree {st["deg"]}, unit shift {st["shift"]}, strip exponents {st["counts"]}. -/',
                f'def c{X} : Step where', f'  N := {lean_poly(st["N"])}', f'  raw := raw{X}',
                f'  c := {lean_poly([(0, st["c"])])}', f'  fs := [{", ".join(st["fs"])}]',
                f'  out := liftP 5 inH{X}', f'  rest := [{", ".join(items)}]', '',
                f'theorem c{X}_check : checkProducts c{X}.ts [] = true := by', '  decide +kernel', '',
                f'theorem raw{X}_below : below 5 raw{X} = true := by', '  decide +kernel', '']
    out += ['end', '', 'end QS.HalfSpeed', '']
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
