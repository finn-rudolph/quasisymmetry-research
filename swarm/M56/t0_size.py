"""M56 t0: size of M40's model with (h, g, s) fully symbolic (three parameters ph, pg, ps), one prime."""
import sys, os, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'M40'))
from m40_engine import Model
import m40_red
p = 67108859
t0 = time.time()
M = Model(p, 9, verbose=False)
print('model %.1fs' % (time.time() - t0), flush=True)
t0 = time.time()
B = M.build(0, 0, 0, params={'ph': (1, 0, 0), 'pg': (0, 1, 0), 'ps': (0, 0, 1)}, verbose=False)
print('build %.1fs; names %d; inv %d (terms %s); odd rows %d, entries %d, terms %d' % (
    time.time() - t0, len(B['names']), len(B['inv']), [len(f) for st, m, f in B['inv']], len(B['odd']),
    sum(len(d) for st, m, d in B['odd']), sum(len(f) for st, m, d in B['odd'] for f in d.values())), flush=True)
used = set()
for st, m, f in B['inv']:
    for i, d in enumerate(f.degrees()):
        if d: used.add(B['names'][i])
print('unused even names:', [n for n in B['names'] if n not in used])
print('degrees of inv:', [f.total_degree() for st, m, f in B['inv']])
t0 = time.time()
Rd = m40_red.reduce_even(B, verbose=True)
print('reduce %.1fs' % (time.time() - t0))
