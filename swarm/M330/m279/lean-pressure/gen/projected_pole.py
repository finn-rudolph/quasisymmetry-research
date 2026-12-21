"""M279 prototype. X313's order of deletions at full speed: with the fourth pole restored, 19's fifth-level tests
are H and the 83-term L; H = -8ω²I²J/3 (X313 review/single.py), and L₈₃ - L = q·J with L the regular 82-term
test of the certificates. As kernel data in A = x 0, A⁻¹ = x 1, ω = x 2, ω⁻¹ = x 3, I = x 4, V = x 5.

From the repository root, after gen/projected_eval.py L and gen/projected_convert.py:
  PYTHONDONTWRITEBYTECODE=1 SW_MEM_GB=2 swarm/sw run M279 -u lean-pressure/gen/projected_pole.py

H and L₈₃ are X313's `Project` contraction with all terms (`sources(True)`, `shapes(True)`) after
restoring y4·B·K⁻¹·u⁴ in the fourth shape, as in review/single.py `crosscheck`; computed once with the upper
inputs erased (as gen/projected_convert.py `lower`) and once without, and asserted equal. Output
QS/Data/ProjectedFullPole.lean:

  Hreg = dH·H,  L83 = dL·L₈₃ (integer coefficients),
  hcheck:  nH·Hreg + gH·rawJ = 0            (gH = 8·dH·nH/(3·dJ)·ω²I², one term)
  lcheck:  -nL·Lreg + cL·L83 + qJ·rawJ = 0  (Lreg = FullEval.Lreg, rawJ = FullConvert.rawJ = dJ·y4)
"""
from fractions import Fraction
from pathlib import Path
import hashlib
import io
import math
import sys
import traceback
from contextlib import redirect_stdout

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'lean-pressure/gen'))
import projected_convert as pc  # noqa: E402
from projected_convert import (Project, Regular, add, mul, scale, mono, from_flint, ints, cpoly, lean_poly,  # noqa: E402
                               parse_cpoly, to_laurent1, DATA)
import sympy as sp  # noqa: E402

OUT = DATA / 'ProjectedFullPole.lean'


def restored(erase):
    p = Regular(1)
    if erase:
        for k in p.source:
            if k.startswith('g') or k in ('I6', 'j4', 'a2', 'b2', 'a4', 'b4'):
                p.source[k] = p.O
    with redirect_stdout(io.StringIO()):
        p.complete3()
        p.complete4()
    J = p.y4
    x, y, t = p.V[4]
    p.V[4] = x, y + p.y4 * p.B * p.g['Ki'] * p.u ** 4, t
    p.forward(4)
    alt = Project(p)
    alt.sources(True)
    alt.shapes(True)
    out = alt.contract()
    return {k: from_flint(p, f) for k, f in (('J', J), ('F', p.y3), ('D', p.d4), ('H', out['H']),
                                             ('L', out['L']))}


A, W, I, V = sp.symbols('A W I V')
SYMS = (A, W, I, V)


def to_sympy(p):
    """Laurent dict (A, w, I, V, ...) -> polynomial after multiplying by A^a W^b; returns (expr, a, b)."""
    a = max(0, -min((m[0] for m in p), default=0))
    b = max(0, -min((m[1] for m in p), default=0))
    e = sum(sp.Rational(z.numerator, z.denominator) * A ** (m[0] + a) * W ** (m[1] + b) * I ** m[2] * V ** m[3]
            for m, z in p.items())
    return sp.expand(e), a, b


def from_sympy4(e, a=0, b=0):
    out = {}
    for (i, j, l, v), z in sp.Poly(e, *SYMS).terms():
        out[(i - a, j - b, l, v, 0, 0, 0)] = Fraction(int(z.p), int(z.q))
    return out


def main():
    er = restored(True)
    full = restored(False)
    for k in er:
        assert er[k] == full[k], k
    print('pole-restored H, L and the lower tests do not depend on the erased upper inputs')
    J, H, L83 = er['J'], er['H'], er['L']
    dJ, rawJ = ints(J)
    convtext = (DATA / 'ProjectedFullConvert.lean').read_text()
    assert cpoly({m: Fraction(z) for m, z in rawJ.items()}, 1) == sorted(parse_cpoly(convtext, 'rawJ')), 'rawJ'
    for k in 'FD':
        assert cpoly({m: Fraction(z) for m, z in ints(er[k])[1].items()}, 1) == \
            sorted(parse_cpoly(convtext, 'raw' + k)), k
    # H = -8ω²I²J/3
    w2I2 = mono(w=2, I=2)
    assert add(H, scale(mul(w2I2, J), Fraction(-8, 3)), -1) == {}
    print('H = -8ω²I²J/3, terms', len(H))
    # L₈₃ - L = q·J
    evaltext = (DATA / 'ProjectedFullEval.lean').read_text()
    Lreg = to_laurent1(parse_cpoly(evaltext, 'Lreg'))
    ratio = Fraction(172800)
    L82 = scale(Lreg, 1 / ratio)
    print('L83 terms', len(L83), 'L82 terms', len(L82))
    diff = add(L83, L82, -1)
    de, da, db = to_sympy(diff)
    je, ja, jb = to_sympy(J)
    q, r = sp.div(de, je, *SYMS)
    assert r == 0, 'L83 - L not a multiple of J'
    qd = from_sympy4(q, da - ja, db - jb)
    assert add(add(L83, L82, -1), mul(qd, J), -1) == {}
    print('L83 - L = q·J, q terms', len(qd))
    dH, Hint = ints(H)
    dL, Lint = ints(L83)
    # nH·Hreg + gH·rawJ = 0 with Hreg = dH·H, rawJ = dJ·J: gH = 8·dH·nH/(3·dJ)·ω²I².
    gc = Fraction(8 * dH, 3 * dJ)
    nH = gc.denominator
    gH = scale(w2I2, gc * nH)
    assert add(scale(H, dH * nH), scale(mul(gH, J), dJ)) == {}
    # -nL·Lreg + cL·L83 + qJ·rawJ = 0, Lreg = ratio·L82 = ratio·(L₈₃ - q·J):
    # nL·ratio·L₈₃ - nL·ratio·q·J = nL·Lreg; L83 = dL·L₈₃, rawJ = dJ·J.
    cLf = ratio / dL
    qf = -ratio / dJ
    den = math.lcm(cLf.denominator, ints(scale(qd, qf))[0])
    nL = den
    cL = cLf * nL
    qJ = scale(qd, qf * nL)
    assert cL.denominator == 1 and ints(qJ)[0] == 1
    assert add(add(scale(Lreg, -nL), scale(L83, cL * dL)), mul(qJ, scale(J, dJ))) == {}
    print('dH', dH, 'nH', nH, 'gH', gH, 'dL', dL, 'nL', nL, 'cL', cL, 'qJ terms', len(qJ))
    emit({m: Fraction(z) for m, z in Hint.items()}, {m: Fraction(z) for m, z in Lint.items()}, nH, gH, nL, int(cL),
         qJ)


def emit(Hreg, L83, nH, gH, nL, cL, qJ):
    out = ['module', '', 'public import QS.Data.ProjectedFullConvert', '',
           '/-! Generated by gen/projected_pole.py (M279 prototype). X313\'s order of deletions at full speed. With',
           'the fourth pole restored, the fifth-level tests of 19 (X313 `Project`, all terms) are `Hreg` = dH·H and',
           '`L83` = dL·L₈₃. `hcheck`: nH·Hreg + gH·rawJ = 0 (H = -8ω²I²J/3). `lcheck`: -nL·Lreg + cL·L83 + qJ·rawJ = 0',
           '(L₈₃ = L + q·J with L the regular test `FullEval.Lreg` / 172800). Variables A = x 0, A⁻¹ = x 1, ω = x 2,',
           'ω⁻¹ = x 3, I = x 4, V = x 5. -/', '',
           '@[expose] public section', '', 'namespace QS.Projected.FullPole', '',
           'open QS.Cert QS.Projected QS.Projected.FullEval QS.Projected.FullConvert', '', 'noncomputable section', '',
           f'def Hreg : CPoly := {lean_poly(cpoly(Hreg, 1))}', '',
           f'def L83 : CPoly := {lean_poly(cpoly(L83, 1))}', '',
           f'def gH : CPoly := {lean_poly(cpoly(gH, 1))}', '',
           f'def qJ : CPoly := {lean_poly(cpoly(qJ, 1))}', '',
           f'theorem hcheck : checkProducts [[{lean_poly([(0, nH)])}, Hreg], [gH, rawJ]] [] = true := by',
           '  decide +kernel', '',
           f'theorem lcheck : checkProducts [[{lean_poly([(0, -nL)])}, Lreg], [{lean_poly([(0, cL)])}, L83], '
           '[qJ, rawJ]] [] = true := by', '  decide +kernel', '',
           'end', '', 'end QS.Projected.FullPole', '']
    OUT.write_text('\n'.join(out))
    data = OUT.read_bytes()
    print(OUT.name, 'bytes', len(data), 'sha256', hashlib.sha256(data).hexdigest())


if __name__ == '__main__':
    try:
        if not __debug__:
            raise RuntimeError('Run with assertions enabled')
        assert pc
        main()
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
