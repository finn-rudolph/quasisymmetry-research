# Last updated 2026-11-21 08:52 by the brief writer of X38 (Claude Opus 5.5)
"""Line system (swarm/M53/cert_line.py format) of CORE10 (stage 10, all 19 polynomials, or stage 9 with --stage9)
on a line (h0, g0, s0) = (a0 + a1 t, b0 + b1 t, c0 + c1 t), plus the Rabinowitsch row h0 g0 s0 * tt - 1.
CORE10's 18 pivots are parameter monomials, so the specialised core is the core of the line wherever h0 g0 s0 != 0.
usage: mkline63.py OUT.json "a0,a1" "b0,b1" "c0,c1" [--stage9] [--drop 13,14,18]  (run from the repository root)
--drop leaves out the listed core polynomials (13, 14, 18 lie in I_9 exactly over Z[h0, g0, s0]: same ideal)."""
import sys, os
from fractions import Fraction
sys.path.insert(0, 'swarm/M46'); sys.path.insert(0, 'swarm/M53')
import m46lib
from cert_line import poly_to_line, write_system

out = sys.argv[1]
lin = [tuple(Fraction(x) for x in s.split(',')) for s in sys.argv[2:5]]
drop = set()
if '--drop' in sys.argv:
    i = sys.argv.index('--drop'); drop = {int(x) for x in sys.argv[i + 1].split(',')}; del sys.argv[i:i + 2]
stage = 'stage9' if '--stage9' in sys.argv else 'stage10'
core = m46lib.load_core(stage)
X = m46lib.X
names = X + ['tt', 'h0', 'g0', 's0']
line = {'h0': lin[0], 'g0': lin[1], 's0': lin[2]}
polys, labels = [], []
for k, q in enumerate(core):
    if k in drop:
        continue
    terms = {}
    for e, cp in q.items():
        for a, c in cp.items():
            terms[tuple(e) + (0,) + tuple(a)] = Fraction(c)
    jet, P = poly_to_line(terms, names, line)
    polys.append(P); labels.append('core%d' % k)
g = {(0, 0, 0, 0, 0, 1, 1, 1, 1): Fraction(1), (0,) * 9: Fraction(-1)}
jet, P = poly_to_line(g, names, line)
polys.append(P); labels.append('guard*tt-1')
sha = write_system(out, 't', jet, polys, labels, dict(core='CORE10 ' + stage, drop=sorted(drop), sha=m46lib.CORE_SHA256, line=sys.argv[2:5]))
print('vars', jet, 'polys', len(polys), 'terms', sum(len(p) for p in polys),
      'max t-degree', max(k for p in polys for (k, e) in p), 'max x-degree', max(sum(e) for p in polys for (k, e) in p),
      sha[:16])
