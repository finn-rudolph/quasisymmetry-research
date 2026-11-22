"""M65 s2: parity argument for real zeros of the single stage-10 functions on the real stage-9 cover.

Input: the prior-art logs (prior/realfib_*.txt): at 12 rational parameter points, the certified signs of the five
informative stage-10 rows of CORE10 at every real point of the stage-9 fibre.
Argument (hand; see result.md): let P0, P1 lie in one connected component ("chamber") of the complement in R^3 of
the planes where the fibre degree drops or a guard vanishes (h, g, s, h - s, 4h + 5g, g - 2h, 2h + s).  Over a generic
path from P0 to P1 inside the chamber the real cover is a compact real curve (degree 536 constant, no point escapes);
its arcs join points over the two ends or two points over the same end.  If a function f has no zero on that curve,
both ends of every arc carry the same sign of f, so n_+(P0) = n_+(P1) mod 2 and n_-(P0) = n_-(P1) mod 2.
Hence a change of parity of n_+ (equivalently of n_-: n_+ + n_- is even off the drop planes) between two points of
one chamber proves a real zero of f on the real cover over the chamber (given msolve's real boxes: CLAIM).
Output: the table of counts, chambers, and the parity classes per chamber.
"""
import re, os, sys
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__))
rows = (8, 5, 9, 6, 17)
pts = {}
for fn in ('realfib_1_6_1.txt', 'realfib_1_m2_3o2.txt', 'realfib_grid.txt'):
    cur = None
    for line in open(os.path.join(HERE, 'prior', fn)):
        m = re.match(r'P = \((.*?)\): msolve .* (\d+) real points', line)
        if m:
            cur = tuple(Fr(x.strip()) for x in m.group(1).split(','))
            pts[cur] = {'n': int(m.group(2))}
            continue
        m = re.match(r'\s+core\[\s*(\d+)\]: \+\s*(\d+) -\s*(\d+) undecided\s+(\d+)', line)
        if m and cur is not None and int(m.group(1)) in rows:
            assert int(m.group(4)) == 0
            pts[cur][int(m.group(1))] = (int(m.group(2)), int(m.group(3)))
planes = [('h', lambda h, g, s: h), ('g', lambda h, g, s: g), ('s', lambda h, g, s: s), ('h-s', lambda h, g, s: h - s),
          ('4h+5g', lambda h, g, s: 4 * h + 5 * g), ('g-2h', lambda h, g, s: g - 2 * h), ('2h+s', lambda h, g, s: 2 * h + s)]
sg = lambda x: '+' if x > 0 else ('-' if x < 0 else '0')
out = []
out.append('point (h,g,s) | g*v | region | chamber (signs of ' + ', '.join(n for n, _ in planes) + ') | real | ' +
           ' | '.join('core[%d] +/-' % r for r in rows))
cham = {}
for P, d in pts.items():
    h, g, s = P
    gv = g * (g - 4 * h + 4 * s)
    reg = 'ell' if gv > 0 else ('hyp' if gv < 0 else 'par')
    c = ''.join(sg(f(h, g, s)) for _, f in planes)
    cham.setdefault(c, []).append(P)
    out.append('(%s, %s, %s) | %s | %s | %s | %d | ' % (h, g, s, gv, reg, c, d['n']) + ' | '.join('%d/%d' % d[r] for r in rows))
out.append('')
out.append('Chambers with at least two sample points, and the parity (n_+ mod 2) of each row:')
for c, Ps in cham.items():
    if len(Ps) < 2 or '0' in c:
        continue
    out.append('chamber %s:' % c)
    for P in Ps:
        h, g, s = P
        gv = g * (g - 4 * h + 4 * s)
        out.append('   (%s, %s, %s)  g*v = %s   parities n_+: ' % (h, g, s, gv) + ' '.join('core[%d]:%d' % (r, pts[P][r][0] % 2) for r in rows))
    for r in rows:
        par = set(pts[P][r][0] % 2 for P in Ps)
        if len(par) > 1:
            out.append('   => core[%d] has a real zero on the real cover over this chamber (parity of n_+ changes)' % r)
open(os.path.join(HERE, 'runs', 'parity.txt'), 'w').write('\n'.join(out) + '\n')
print('\n'.join(out))
