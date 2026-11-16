"""Check: generators computed with killed high jets equal those computed in the full ring (L = 7: nominal stage 9)."""
import sys, time
from tower import *
L = int(sys.argv[1]) if len(sys.argv) > 1 else 7
t0 = time.time()
R1, S1, g1 = generators(L)
print('killed build', time.time() - t0, 'vars', len(R1.names)); t0 = time.time()
R2, S2, g2 = generators(L, full=True)
print('full build', time.time() - t0, 'vars', len(R2.names))
ok = True
for a, b in zip(g1, g2):
    assert a['name'] == b['name']
    da = {tuple((R1.names[i], e) for i, e in enumerate(m) if e): c for m, c in a['f'].to_dict().items()}
    db = {tuple((R2.names[i], e) for i, e in enumerate(m) if e): c for m, c in b['f'].to_dict().items()}
    same = da == db
    ok = ok and same
    print(a['name'], 'stage', a['stage'], 'terms', len(a['f']), 'equal' if same else 'DIFFERENT')
print('ALL OK' if ok else 'FAILED')
