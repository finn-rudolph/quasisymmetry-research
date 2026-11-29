"""Compare M119's stage-9/10 residuals (alg_jets.py --save-remainders file) with the referee's direct remainders
(direct_engine.py --python-linear output .sing) in the same five coordinates: Q-linear spans of the polynomials.

usage: python compare_span.py M119_RESIDUALS DIRECT_SING [stage_lines]
  stage_lines: how many lines of the M119 file to use (1 = stage 9 only, 2 = stages 9 and 10)
"""
import re, sys
import flint
VARS = ('a4k0', 'a4k1', 'a4k2', 'a3k0', 'a3k1')
ctx = flint.fmpq_mpoly_ctx.get(VARS, 'deglex')
env = dict(zip(VARS, ctx.gens()))


def parse(s):
    s = s.strip().replace('^', '**')
    return eval(re.sub(r'(\d+)/(\d+)', r'flint.fmpq(\1,\2)', s), {'flint': flint, **env})


nl = int(sys.argv[3]) if len(sys.argv) > 3 else 1
m119 = [parse(p) for line in open(sys.argv[1]).read().splitlines()[:nl] for p in line.split(',')]
txt = open(sys.argv[2]).read()
body = txt.split('ideal E2=\n', 1)[1].split(';\n', 1)[0]
mine = [parse(p) for p in body.split(',\n')]


def rank(polys):
    monos = sorted({m for p in polys for m in p.monoms()})
    idx = {m: i for i, m in enumerate(monos)}
    rows = []
    for p in polys:
        r = [flint.fmpq(0)] * len(monos)
        for m, c in zip(p.monoms(), p.coeffs()):
            r[idx[m]] = c
        rows.append(r)
    return flint.fmpq_mat(rows).rank() if rows else 0


rm, rd, ru = rank(m119), rank(mine), rank(m119 + mine)
print(f'M119: {len(m119)} polynomials, rank {rm}; direct: {len(mine)} polynomials, rank {rd}; together rank {ru}')
print('M119 residuals lie in the Q-span of the direct remainders:', ru == rd)
print('direct remainders lie in the Q-span of M119 residuals:', ru == rm)
