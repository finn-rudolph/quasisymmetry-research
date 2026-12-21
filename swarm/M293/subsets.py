"""M293. Which of the leftover equations of local.py make the system inconsistent (slice g rational)?"""
import sys
sys.path.insert(0, "swarm/M293")
from elim import *
G = sys.argv[1]; Lmax = int(sys.argv[2])
loc = Loc(G, depth=Lmax)
free = {2: {'X': 'A'}, 3: {'U': 'R', 'V': 'R'}}
for i in range(2, Lmax + 1):
    loc.step(free.get(i, {}))
loc.linear_units()
labs = [k for k, _ in loc.eqs]
print('g', G, 'labels', labs, flush=True)
def upto(m, kinds='MNAB'):
    return [k for k in labs if int(k[1:]) <= m and k[0] in kinds]
tests = [upto(5), upto(6), upto(6, 'MB'), upto(6, 'MN'), upto(7, 'M'), upto(7, 'MA'), upto(7, 'MB'), upto(7, 'MN'), upto(7, 'NAB')]
for t in tests:
    G_ = groebner(loc, t, show=False, timeout=100)
    print(t, '->', 'NO ANSWER' if G_ is None else 'UNIT' if G_.strip() == '1' else 'NOT UNIT (%d chars)' % len(G_), flush=True)
