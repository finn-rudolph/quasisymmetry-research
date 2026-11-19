# Last updated 2026-11-19 11:41 by M55 (Claude Opus 5.5)
"""Singular std (characteristic p) of msolve-format input files, read by own code (K40: one leg off qslib/msolve):
unit ideal or not, dimension, and the leading monomials of a small basis.  usage: ms_sing_check.py FILE.ms ..."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from singrun import run
for fn in sys.argv[1:]:
    L = open(fn).read().split('\n')
    vs = L[0].strip().split(',')
    p = int(L[1])
    rows = '\n'.join(L[2:]).strip().rstrip(',').split(',\n')
    s = 'ring r = %d, (%s), dp; option(redSB);\nideal I = %s;\nideal G = std(I);\n' % (p, ','.join(vs), ',\n'.join(rows))
    s += 'print("UNIT " + string(G[1] == 1) + " DIM " + string(dim(G)) + " SIZE " + string(size(G)));\n'
    s += 'if (size(G) < 20) { int i; for (i = 1; i <= size(G); i++) { print("  LM " + string(leadmonom(G[i]))); } }\nquit;\n'
    sf = fn + '.chk.sing'
    open(sf, 'w').write(s)
    rc, el, peak, why = run(sf, sf + '.out', 600, 2.5)
    txt = open(sf + '.out').read().split('\n')
    errs = [l for l in txt if l.lstrip().startswith('?')]
    print('%s: %s %s (%.1f s%s)' % (os.path.basename(fn), [l for l in txt if l.startswith('UNIT')],
                                   ' '.join(l.strip()[3:] for l in txt if l.startswith('  LM')), el,
                                   ', ERRORS %s' % errs[:2] if errs else ''), flush=True)
    os.remove(sf)
