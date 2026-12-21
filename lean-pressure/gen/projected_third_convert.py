"""X313's 26C conversion (certificates.py `third`, `bivar` with ratio 4/3) as kernel data. From M279
(branch M279 at cabacb1), harvested by M330: only the strip factors that occur are written (none do).

From the repository root, after gen/projected_cert.py:
  PYTHONDONTWRITEBYTECODE=1 swarm/sw run M330 -u lean-pressure/gen/projected_third_convert.py \
      scratch/M330/certificates.json

X313 `Third` (X158 C: shear off, the cubic wave added before order four, n = 4ω/3) after its 8 + 8 pivots.
Inputs Q = Q₃[-1], R = Q₄[-1], S = Q₄[0] and the relation input Q₂[-1] = (16ω²/243)(9Ag² + Aω² - 18gω - 27/4),
g = I - ωA/3, in A = x 0, A⁻¹ = x 1, ω = x 2, ω⁻¹ = x 3, I = x 4. With r = I/ω - A/3 (so g = ωr) and Q₂[-1] = 0,
i.e. ω²Σ = 27/4 for Σ = 9Ar² + A - 18r, X313 substitutes I = ω(r + A/3), divides out units, replaces ω² by
27/(4Σ), strips A, A ± 1, Σ and content. Each input X gives one `Step` (QS/Lib/CertStep.lean):

  N·raw + c·∏ fs·X' + h_A·relA + h_r·relr + h_B·relB = 0   (A, A⁻¹, ω, ω⁻¹, I, A' = x 5, r = x 6)

with X' = `liftP 5 inTX` of QS/Data/ThirdSpeedExclusionCert, relA = A' - A, relr = 3I - 3ωr - ωA,
relB = 4ω²(9Ar² + A - 18r) - 27, fs powers of A, A - 1, A + 1, Σ.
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
import projected_half_convert as ph  # noqa: E402
from projected_convert import (add, mul, scale, mono, divide, ints, cpoly, from_flint, lean_poly,  # noqa: E402
                               ZERO, iA, iW, iI)
from projected_half_convert import iAp, to_sym, from_sym, As, rs  # noqa: E402
import sympy as sp  # noqa: E402

OUT = pc.DATA / 'ThirdSpeedExclusionConvert.lean'
NAMES = ['Q', 'R', 'S']
NN = Fraction(27, 4)


def third_inputs():
    """X313 certificates.third up to bivar: the Third instance and the inputs (flint)."""
    cert_mod = __import__('certificates')
    p = cert_mod.Third()
    with redirect_stdout(io.StringIO()):
        p.prepare()
        p.step(2)
        p.step(3)
        for key in [('Q2', 0, 1, 'b11'), ('C32', 0, 1, 'c21'), ('Q2', 1, 0, 'b02'), ('C32', 1, 0, 'b20'),
                    ('Q3', 1, 0, 'c12'), ('Q2', 0, 0, 'pp'), ('C32', 0, 0, 'I4'), ('Q3', 0, 0, 'c30')]:
            p.pivot(*key)
        p.update()
        p.step(4)
        p.source.update(U=p.g['U'], V=p.g['V'])
        for key in [('C43', 2, 0, 'U'), ('C42', 2, 0, 'V'), ('C43', 0, 0, 'e13'), ('C42', 0, 1, 'e31'),
                    ('C43', 0, 1, 'e04'), ('C42', 0, 0, 'pp2'), ('C42', 1, 0, 'e22'), ('Q4', 1, 0, 'e40')]:
            p.pivot(*key)
    assert not p.source['U'] and p.source['V'] == 4 * p.om ** 3 / 243
    q2 = p.ku(p.data['Q2'], -1)
    g = p.I - p.om * p.A / 3
    assert not p.reduce(q2 - 16 * p.om ** 2 * (9 * p.A * g ** 2 + p.A * p.om ** 2 - 18 * g * p.om
                                                - pc_fmpq(27, 4)) / 243)
    fs = [p.ku(p.data['Q3'], -1), p.ku(p.data['Q4'], -1), p.ku(p.data['Q4'], 0)]
    return p, q2, fs, cert_mod.third()


def pc_fmpq(a, b):
    from flint import fmpq
    return fmpq(a, b)


def main():
    payload = Path(sys.argv[1]).read_bytes()
    assert hashlib.sha256(payload).hexdigest() == pc.SHA
    cert = json.loads(payload)['third']
    p, q2, inputs, reference = third_inputs()
    # r in tuple slot v (layout 2: x 6), A' in slot R (x 5)
    Sg = add(add(scale(mono(A=1, v=2), 9), mono(A=1)), scale(mono(v=1), -18))          # 9Ar² + A - 18r
    val = add(mono(w=1, v=1), scale(mono(A=1, w=1), Fraction(1, 3)))                   # I = ω(r + A/3)
    relA = add(mono(R=1), mono(A=1), -1)
    relr = scale(add(mono(I=1), val, -1), 3)                                            # 3I - 3ωr - ωA
    relB = scale(add(mul(mono(w=2), Sg), {ZERO: NN}, -1), 4)                            # 4ω²Σ - 27
    facs = {'fA': mono(A=1), 'fAm': add(mono(A=1), {ZERO: Fraction(1)}, -1),
            'fAp': add(mono(A=1), {ZERO: Fraction(1)}), 'fS': Sg}
    # the relation input
    rq = from_flint(p, q2)
    dq, rqi = ints(rq)
    rawQ2 = {m: Fraction(z) for m, z in rqi.items()}
    _, q2v = divide(rawQ2, iI, val)
    kq = Fraction(4 * dq, 243)          # rawQ2 = dq·(4ω²/243)·(4ω²Σ - 27) = kq·ω²·relB at I = val
    assert add(q2v, scale(mul(mono(w=2), relB), kq), -1) == {}
    print('rawQ2', len(rawQ2), 'terms, den', dq, '; at I = ω(r + A/3): rawQ2 =', kq, '· ω² · relB')
    steps, raws = [], {}
    for j, (X, f) in enumerate(zip(NAMES, inputs)):
        raw = from_flint(p, f)
        assert all(m[3] == 0 for m in raw)           # no V
        den0, ri = ints(raw)
        raw = {m: Fraction(z) for m, z in ri.items()}
        raws[X] = raw
        hI, d = divide(raw, iI, val)
        a = min(m[iA] for m in d)
        b = min(m[iW] for m in d)
        d1 = mul(d, mono(A=-a, w=-b))
        assert all(m[iW] % 2 == 0 and m[iW] >= 0 for m in d1)
        deg = max(m[iW] for m in d1)
        Spow = {}

        def spow(k):
            if k not in Spow:
                Spow[k] = {ZERO: Fraction(1)} if k == 0 else mul(spow(k - 1), Sg)
            return Spow[k]
        groups = {}
        for m, z in d1.items():
            k = list(m)
            i = k[iW]
            k[iW] = 0
            groups.setdefault(i, {})
            groups[i] = add(groups[i], {tuple(k): z})
        # Σ^{deg/2} d1 - d2 = hB·(ω²Σ - N),  d2 = Σ_i c_i N^{i/2} Σ^{(deg-i)/2}
        d2, hB = {}, {}
        w2S = mul(mono(w=2), Sg)
        for i, cpart in groups.items():
            jj = i // 2
            d2 = add(d2, scale(mul(cpart, spow(deg // 2 - jj)), NN ** jj))
            inner = {}
            for t in range(jj):
                term = {ZERO: NN ** (jj - 1 - t)}
                for _ in range(t):
                    term = mul(term, w2S)
                inner = add(inner, term)
            hB = add(hB, mul(mul(cpart, spow(deg // 2 - jj)), inner))
        k = sp.Poly(to_sym(d2), As, rs, domain=sp.QQ)
        Ssym = to_sym(Sg)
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
            kk[iA], kk[ph.ir] = row[0], row[1]
            fin[tuple(kk)] = Fraction(int(row[2]))
        XpL = from_sym(Xp.as_expr())
        (mk, zk), = list(fin.items())[:1]
        kappa = XpL[mk] / zk
        assert add(XpL, scale(fin, kappa), -1) == {}
        fs = ['fA'] * counts[0] + ['fAm'] * counts[1] + ['fAp'] * counts[2] + ['fS'] * counts[3]
        fprod = {ZERO: Fraction(1)}
        for g in fs:
            fprod = mul(fprod, facs[g])
        cont = Fraction(*map(int, sp.fraction(sp.cancel(sp.expand(to_sym(d2)) /
                                                        sp.expand(to_sym(fprod) * Xp.as_expr())))))
        assert add(d2, scale(mul(fprod, XpL), cont), -1) == {}
        const_ = cont * kappa
        N = mul(spow(deg // 2), mono(A=-a, w=-b))
        finS = {}
        for m, z in fin.items():
            kk = list(m)
            kk[iAp], kk[iA] = kk[iA], 0
            finS[tuple(kk)] = z
        E0 = add(mul(N, raw), scale(mul(fprod, finS), const_), -1)
        hA, E1 = divide(E0, iAp, mono(A=1))
        hr, E2 = divide(E1, iI, val)
        assert add(E2, mul(hB, add(mul(mono(w=2), Sg), {ZERO: NN}, -1)), -1) == {}, X
        hr, hB = scale(hr, Fraction(1, 3)), scale(hB, Fraction(1, 4))
        check = add(add(add(E0, mul(hA, relA), -1), mul(hr, relr), -1), mul(hB, relB), -1)
        assert check == {}
        parts = [N, {ZERO: const_}, hA, hr, hB]
        den = math.lcm(*(ints(x)[0] for x in parts))
        assert (-const_ * den).denominator == 1
        steps.append(dict(X=X, N=cpoly(scale(N, den), 2), c=int(-const_ * den), fs=fs,
                          rest=[(cpoly(scale(hA, -den), 2), 'relA'), (cpoly(scale(hr, -den), 2), 'relr'),
                                (cpoly(scale(hB, -den), 2), 'relB')], counts=counts, deg=deg, shift=(a, b)))
        print(X, 'raw', len(raw), 'deg ω', deg, 'shift', (a, b), 'strip', counts, 'c', int(-const_ * den),
              'den', den, 'N', len(N), 'hA hr hB', len(hA), len(hr), len(hB), flush=True)
    used = {g for st in steps for g in st['fs']}
    emit(raws, rawQ2, kq, steps, relA, relr, relB, {k: f for k, f in facs.items() if k in used})


def emit(raws, rawQ2, kq, steps, relA, relr, relB, facs):
    out = ['module', '', 'public import QS.Data.ThirdSpeedExclusionCert', 'public import QS.Lib.CertStep', '',
           '/-! Generated by gen/projected_third_convert.py. X313 certificates.py `third`, for 26C:',
           'the inputs Q = Q₃[-1], R = Q₄[-1], S = Q₄[0] and the relation input `rawQ2` = Q₂[-1] (scaled) of X313',
           '`Third` after its pivots, in A = x 0, A⁻¹ = x 1, ω = x 2, ω⁻¹ = x 3, I = x 4, and their conversion',
           '`c{X}` to the certificate inputs `inT{X}` of `ThirdSpeedExclusionCert`, lifted by `liftP 5` to A\' = x 5, r = x 6',
           '(r = I/ω - A/3), using relA = A\' - A, relr = 3I - 3ωr - ωA and relB = 4ω²(9Ar² + A - 18r) - 27',
           f'(Q₂[-1] = 0; at I = ω(r + A/3), rawQ2 = {kq}·ω²·relB). -/', '',
           '@[expose] public section', '', 'namespace QS.ThirdSpeed', '',
           'open QS.Cert QS.Products', '', '-- Generated tables: the linters check nothing here and cost seconds on large files (M330).', 'set_option linter.all false', '', 'noncomputable section', '',
           f'def rawQ2 : CPoly := {lean_poly(cpoly(rawQ2, 1))}']
    for X in NAMES:
        out.append(f'def raw{X} : CPoly := {lean_poly(cpoly(raws[X], 1))}')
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
                f'  out := liftP 5 inT{X}', f'  rest := [{", ".join(items)}]', '',
                f'theorem c{X}_check : checkProducts c{X}.ts [] = true := by', '  decide +kernel', '',
                f'theorem raw{X}_below : below 5 raw{X} = true := by', '  decide +kernel', '']
    out += ['end', '', 'end QS.ThirdSpeed', '']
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
