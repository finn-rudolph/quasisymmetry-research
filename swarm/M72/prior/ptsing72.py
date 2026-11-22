# Last updated 2026-11-22 14:44 by the prior-art checker of M72 (Claude Opus 5.5)
"""Point test of a line system (cert72 JSON) at t = t0 mod P with Singular std: rows only (no inverse row) or with it.
Prints dim and vdim of the ideal (dim -1 = unit ideal). Singular input written here, not through qslib (K40).
usage: ptsing72.py SYS.json t0 [inv 0|1] [seconds]"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from singrun import run
S = json.load(open(sys.argv[1]))
t0 = int(sys.argv[2]); inv = int(sys.argv[3]) if len(sys.argv) > 3 else 0
sec = float(sys.argv[4]) if len(sys.argv) > 4 else 600
P = int(S['source']['p']) if 'source' in S and 'p' in S['source'] else 2147483647
names = S['vars']
polys = []
for p in S['polys']:
    if p['label'] == 'inv' and not inv:
        continue
    d = {}
    for k, e, c in p['terms']:
        from fractions import Fraction
        c = Fraction(c)
        v = c.numerator % P * pow(c.denominator, -1, P) * pow(t0, int(k), P) % P
        d[tuple(e)] = (d.get(tuple(e), 0) + v) % P
    terms = ['%d%s' % (v, ''.join('*%s^%d' % (n, a) for n, a in zip(names, e) if a)) for e, v in d.items() if v]
    if terms:
        polys.append('+'.join(terms))
base = sys.argv[1] + '.t%d.inv%d' % (t0, inv)
open(base + '.sing', 'w').write('ring r = %d, (%s), dp;\noption(redSB);\nideal I =\n%s;\nideal G = std(I);\n'
                                'print("DIM " + string(dim(G)));\nprint("VDIM " + string(vdim(G)));\nquit;\n'
                                % (P, ','.join(names), ',\n'.join(polys)))
rc, el, peak, why = run(base + '.sing', base + '.out', sec, 2.8)
out = open(base + '.out').read()
print('%s t0=%d inv=%d: %s rc=%s %.1fs %.2fGB %s' % (os.path.basename(sys.argv[1]), t0, inv,
      ' '.join(l for l in out.split('\n') if l.startswith(('DIM', 'VDIM'))), rc, el, peak, why or ''))
