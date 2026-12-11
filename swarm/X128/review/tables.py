"""Referee's own reader of the frozen sources (no lane code).

- `field.txt`, `rows_jet.txt`, `rows_chart.txt` of swarm/M146/attach/rows, parsed by flint's parser.
- The Lean tables of lean/QS/Data/TStar4.lean, decoded here (bijective base 24, symbol order of
  `QS.TStar.symbols`), and compared with the text files.
"""
import re
from fractions import Fraction
from pathlib import Path
from flint import fmpq, fmpq_mpoly, fmpq_mpoly_ctx

ROOT = Path(__file__).resolve().parents[3]
SRC = ROOT / 'swarm/M146/attach/rows'
LEAN = ROOT / 'lean/QS/Data/TStar4.lean'

CONSTS = ['dl', 'hF', 'hFF', 'hFFF', 'hFFFF', 'omF', 'omG', 'lFF', 'lFG', 'lGG',
          'mFFF', 'mFFG', 'mFGG', 'mGGG']
LEAN_SYMBOLS = ['t', 'c', 'd', 'a', 'u', 'v', 'e', 'ti', 'ci', 'di'] + CONSTS   # QS.TStar.symbols
JETS = ['r2', 'r3', 'r4', 'r5', 'r6', 's2', 's3', 's4', 's5', 's6']
SRCVARS = ['t', 'ti', 'c', 'ci', 'd', 'di', 'a', 'u', 'v', 'e'] + JETS + CONSTS
SCTX = fmpq_mpoly_ctx.get(tuple(SRCVARS))


def text_poly(fname, name, ctx=SCTX):
    body = re.search(r'^poly ' + name + r' = (.*);$', (SRC / fname).read_text(), re.M)[1]
    return fmpq_mpoly(body, ctx)


def laurent_normal(f, ctx=SCTX):
    """Cancel t*ti, c*ci, d*di: keep only one of each pair in every monomial."""
    names = ctx.names()
    pairs = [(names.index(a), names.index(a + 'i')) for a in 'tcd']
    out = {}
    for e, cf in f.terms():
        e = list(map(int, e))
        for i, j in pairs:
            k = min(e[i], e[j])
            e[i] -= k
            e[j] -= k
        key = tuple(e)
        out[key] = out.get(key, fmpq(0)) + cf
    return ctx.from_dict({k: v for k, v in out.items() if v != 0})


def lean_table(name):
    txt = LEAN.read_text()
    m = re.search(r'def ' + name + r' : TermTable where\s+scale := 1 / (\d+)\s+chunks := \[([^\]]*)\]', txt)
    scale = int(m[1])
    chunk_names = [s.strip() for s in m[2].split(',')]
    terms = {}
    for cn in chunk_names:
        body = re.search(r'def ' + cn + r' : List \(ℤ × ℕ\) :=\s*\[(.*?)\]\n', txt, re.S)[1]
        for cf, code in re.findall(r'\((-?\d+), (\d+)\)', body):
            code = int(code)
            exps = [0] * 24
            while code:            # factors: n+1 -> digit n % 24, rest n // 24
                code -= 1
                exps[code % 24] += 1
                code //= 24
            key = tuple(exps)
            assert key not in terms
            terms[key] = Fraction(int(cf), scale)
    # to the source context
    out = {}
    for exps, cf in terms.items():
        e = [0] * len(SRCVARS)
        for sym, k in zip(LEAN_SYMBOLS, exps):
            e[SRCVARS.index(sym)] += k
        out[tuple(e)] = fmpq(cf.numerator, cf.denominator)
    return SCTX.from_dict(out)


if __name__ == '__main__':
    import time
    t0 = time.time()
    for comp in ['D_t', 'D_c', 'D_d', 'D_a', 'D_u', 'D_v', 'D_e']:
        f = text_poly('field.txt', comp)
        g = lean_table(comp)
        assert laurent_normal(f) == laurent_normal(g), comp
        print(comp, 'field.txt == Lean table,', len(f), 'terms')
    for row in ['R1_W12', 'R2_W21']:
        f = text_poly('rows_chart.txt', row)
        g = lean_table(row)
        assert laurent_normal(f) == laurent_normal(g), row
        print(row, 'rows_chart.txt == Lean table,', len(f), 'terms')
    # A of field.txt: D_u = A + e - u^2, D_v = A - e - v^2
    g = dict(zip(SRCVARS, SCTX.gens()))
    A = text_poly('field.txt', 'A')
    assert text_poly('field.txt', 'D_u') == A + g['e'] - g['u'] ** 2
    assert text_poly('field.txt', 'D_v') == A - g['e'] - g['v'] ** 2
    print('A: D_u = A + e - u^2 and D_v = A - e - v^2')
    print('time %.1fs' % (time.time() - t0))
