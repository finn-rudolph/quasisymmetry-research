# Last updated 2026-11-23 08:25 by the prior-art checker of M76 (Claude Opus 5.5)
"""Dump the non-unit content factors of M75's eliminations (swarm/M75/macelim.py, stage <= 11, U_m last) for the
given seeds, cylinders r + 4 and 18 r^2 - 30 r - z + 16 removed, to a scratch JSON (input of curve_points.py).
usage: contents.py m seeds out.json      seeds e.g. 11,12,13,14 or 1,2,3,15,16; seeds >= 100 use
       prior/macelim_rand.py (random pivot row among all candidates)"""
import sys, json, time
sys.path.insert(0, 'swarm/M75')
sys.path.insert(0, 'swarm/M76/prior')
import macelim, macelim_rand
from flint import fmpq
m, seeds, out = int(sys.argv[1]), [int(x) for x in sys.argv[2].split(',')], sys.argv[3]
PERMS = {1: ('321', '231'), 2: ('312', '132'), 3: ('123', '213')}[m]
CYL = {'r + 4', '18*r^2 - 30*r - z + 16'}
E = []; t0 = time.time()
for perm in PERMS:
    for s in seeds:
        R = (macelim_rand if s >= 100 else macelim).run(11, perm, s, verbose=False)
        col, prow = R['T'][-1]
        assert R['name'](col) == '1*U%d' % m and set(prow) == {col} and prow[col].is_constant()
        C = {k: f for k, f in R['contents'].items() if k not in CYL}
        E.append(((perm, s), C))
        print('m=%d perm=%s seed=%d: %d factors (cylinders removed), (total deg, deg_A2): %s' % (
            m, perm, s, len(C), sorted((f.total_degree(), f.degrees()[2]) for f in C.values())), flush=True)
json.dump([(o, {k: [(list(map(int, e)), (int(fmpq(c).p), int(fmpq(c).q))) for e, c in f.to_dict().items()]
                for k, f in C.items()}) for o, C in E], open(out, 'w'))
print('%d eliminations in %.0fs -> %s' % (len(E), time.time() - t0, out))
