# Last updated 2026-11-23 16:25 by the strategy assessor of round 10 (Claude Fable 5.2)
"""Where do the missing sheets of s9len_iia.py go?  At chosen points t of the line: the stage-9 rows of chart N in
ratio form WITHOUT the inverse row (dimension and length), and their part on nr2 = 0 (the exceptional divisor of the
ratio chart).  If the rows have no zero on nr2 = 0 and the length is still below 338, the sheets left the ratio chart
at infinity.
usage: s9_noinv.py SYS.json P SCRATCH t1,t2,..."""
import sys, os, json, subprocess, time
from fractions import Fraction
S = json.load(open(sys.argv[1])); P = int(sys.argv[2]); scr = sys.argv[3]
names = S['vars']; jet = [n for n in names if n != 'zt']
body = []
for t0 in [int(x) for x in sys.argv[4].split(',')]:
    polys = []
    for p in S['polys']:
        if p['label'] == 'inv':
            continue
        d = {}
        for k, e, c in p['terms']:
            c = Fraction(c); v = c.numerator % P * pow(c.denominator, -1, P) * pow(t0, int(k), P) % P
            d[tuple(e)] = (d.get(tuple(e), 0) + v) % P
        terms = ['%d%s' % (v, ''.join('*%s^%d' % (n, a) for n, a in zip(names, e) if a)) for e, v in d.items() if v]
        if terms:
            polys.append('+'.join(terms))
    body.append('ring r = %d, (%s), dp;\nideal I = %s;\nideal G = std(I);\nideal G0 = std(I + ideal(nr2));\n'
                'print("t = %d: rows only: dim " + string(dim(G)) + " vdim " + string(vdim(G)) + "; on nr2 = 0: dim " '
                '+ string(dim(G0)) + " vdim " + string(vdim(G0)));\nkill r;' % (P, ','.join(jet), ',\n'.join(polys), t0))
f = os.path.join(scr, 's9_noinv_%d.sing' % P)
open(f, 'w').write('\n'.join(body) + '\nquit;\n')
t = time.time()
r = subprocess.run('ulimit -v 3000000; Singular -q < %s' % f, shell=True, capture_output=True, text=True, timeout=900)
print(r.stdout.strip()); print('%.0f s' % (time.time() - t))
