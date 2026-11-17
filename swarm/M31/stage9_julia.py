"""pure stage-9 core of (AX)(i) at a rational point as a Julia file (exact rational coefficients as BigInt // BigInt are
avoided: Float64 scaled coefficients for HC.jl; the supports are exact).  usage: stage9_julia.py h0 g0 s0 out.jl"""
import sys, os
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import qexp, slices
h0, g0, s0, out = sys.argv[1:5]
E = qexp.QEng(10, h0, g0, s0, verbose=False)
for w in range(5, 11):
    E.solve_stage(w)
by_pass, elim = slices.passes(E)
lines = ['using HomotopyContinuation']
vs = slices.used(by_pass[10], E.names)
lines.append('@var ' + ' '.join(vs))
lines.append('vars = [%s]' % ', '.join(vs))
for w in (9, 10):
    lines.append('S%d = [' % w)
    for f in by_pass[w]:
        d = f.to_dict()
        mx = max(abs(Fraction(int(c.p), int(c.q))) for c in d.values())
        ts = []
        for mon, co in d.items():
            m = '*'.join('%s^%d' % (n, e) for n, e in zip(E.names, mon) if e)
            ts.append('(%r)%s' % (float(Fraction(int(co.p), int(co.q)) / mx), '*' + m if m else ''))
        lines.append('  ' + ' + '.join(ts) + ',')
    lines.append(']')
open(out, 'w').write('\n'.join(lines) + '\n')
print('written', out, 'variables', vs, 'stage 9:', len(by_pass[9]), 'polys with terms', [len(f) for f in by_pass[9]], '; stage 10:', len(by_pass[10]))
