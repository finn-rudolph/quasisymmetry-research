"""M42: stage-9 core of (AX)(i) at a rational slice (M31 engine qexp + stage-pure passes), dump to JSON.
usage: core_slice.py h0 g0 s0 [L]"""
import sys, os, json, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'M31'))
import qexp, slices
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
h0, g0, s0 = sys.argv[1:4]
L = int(sys.argv[4]) if len(sys.argv) > 4 else 10
t0 = time.time()
E = qexp.QEng(L, h0, g0, s0, verbose=False)
for w in range(5, L + 1):
    E.solve_stage(w)
by_pass, elim = slices.passes(E)
print('built %.1fs' % (time.time() - t0), 'eliminated:', elim)
out = {'par': [h0, g0, s0], 'L': L, 'elim': elim}
for w in range(9, L + 1):
    ps = by_pass[w]; vs = slices.used(ps, E.names)
    ix = [E.names.index(v) for v in vs]
    out['stage%d' % w] = {'vars': vs, 'polys': [[[[int(m[i]) for i in ix], str(c)] for m, c in f.to_dict().items()] for f in ps]}
    print('pass', w, 'vars', vs, 'n', len(ps), 'deg', [f.total_degree() for f in ps], 'terms', [len(f) for f in ps])
tag = '_'.join(a.replace('/', 'o').replace('-', 'm') for a in (h0, g0, s0))
json.dump(out, open(os.path.join(HERE, 'runs', 'core_%s_L%d.json' % (tag, L)), 'w'))
