"""write the core of (AX)(i) at a rational parameter point as a Julia file for HomotopyContinuation.jl
usage: core2julia.py h0 g0 s0 out.jl"""
import sys, os, pickle
from fractions import Fraction
from math import gcd
from functools import reduce
HERE = os.path.dirname(os.path.abspath(__file__)); RUNS = os.path.join(HERE, 'runs')
X = ['a2v', 'nr2', 'ni2', 'nr3', 'ni3']
tag = '_'.join(sys.argv[1:4]).replace('/', 'o')
spec = pickle.load(open(os.path.join(RUNS, 'i3_core_at_%s.pkl' % tag), 'rb'))
out = sys.argv[4]
lines = ['# core of (AX)(i) at (h0, g0, s0) = (%s): %d conditions in %s' % (', '.join(sys.argv[1:4]), len(spec), X), 'using HomotopyContinuation', '@var ' + ' '.join(X), 'stages = %s' % [st for st, sd in spec], 'F = [']
for st, sd in spec:
    mx = max(abs(v) for v in sd.values())
    ts = []
    for xk, v in sd.items():
        if v == 0:
            continue
        mon = '*'.join('%s^%d' % (n, e) for n, e in zip(X, xk) if e)
        ts.append('(%r)%s' % (float(v / mx), '*' + mon if mon else ''))
    lines.append('  ' + ' + '.join(ts) + ',')
lines.append(']')
open(out, 'w').write('\n'.join(lines) + '\n')
print('written', out)
