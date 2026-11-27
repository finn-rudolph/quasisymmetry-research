# Last updated 2026-11-27 02:37 by the referee of X45 (Claude Opus 5.5)
"""Referee: the lane's 40 rational rows (rows_q.py, Q) against M40's native engine at further primes.

compare10.py checks every coefficient at 65521 only. Here the same comparison at 65519, 65497 and the two largest
primes below 2^26 (M56's CRT primes), so that the stage-10 rows over Q are tied to M40's engine at five primes.
Usage: swarm/sw run X45 swarm/X45/review/ref_compare10_primes.py
"""
import sys, time
from pathlib import Path
LANE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(LANE))
sys.path.insert(0, str(LANE.parent / 'M40'))
from audit import load
from m40_engine import Model
from m40_crt import primes_below

names, ctx, rows, om = load()
primes = [65519, 65497] + primes_below(2 ** 26, 2)
for P in primes:
    t0 = time.time()
    model = Model(P, 10, verbose=False)
    data = model.build(0, 0, 0, params={'ph': (1, 0, 0), 'pg': (0, 1, 0), 'ps': (0, 0, 1)}, verbose=False)
    assert model.validate(data, verbose=False)
    mod = data['ctx']
    source = {n: i for i, n in enumerate(names)}
    assert all(n in mod.names() for n in names)
    lookup = [source.get(n) for n in mod.names()]

    def red(f):
        return mod.from_dict({tuple(m[j] if j is not None else 0 for j in lookup):
                              int(c.p) * pow(int(c.q), -1, P) % P for m, c in f.to_dict().items()})
    rr = {(int(level), tuple(map(int, m))): r for level, m, r in data['inv']}
    assert rows.keys() == rr.keys()
    bad = [k for k, f in rows.items() if red(f) != rr[k]]
    print('prime', P, 'rows', len(rows), 'disagreeing rows', bad, '%.1f s' % (time.time() - t0), flush=True)
    assert not bad
print('all 40 rational rows agree coefficientwise with M40 native at', primes)
