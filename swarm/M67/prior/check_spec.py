"""M67: checks of the census pipeline (i24_census.py) before the run.
(1) numpy specialisation against a pure-Python one read from the raw CORE10 JSON (as in M65's ref_i24_timing.py),
(2) timing of work() at a few random points.  usage: swarm/sw run M67 swarm/M67/prior/check_spec.py p WORKDIR"""
import sys, os, time, random, gzip, json, hashlib
from fractions import Fraction
p, work = int(sys.argv[1]), sys.argv[2]
sys.argv = ['i24_census.py', str(p), '1', work]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import i24_census as C
blob = open(os.path.join(C.ROOT, 'rounds/R8/cluster_out/M43_CORE10/coresym_L10.json.gz'), 'rb').read()
print('sha256', hashlib.sha256(blob).hexdigest())
raw = json.loads(gzip.decompress(blob).decode())
ix = [raw['names'].index(v) for v in C.X]; ip = [raw['names'].index(v) for v in ('h0', 'g0', 's0')]
rnd = random.Random(7)
for k in range(5):
    pt = tuple(rnd.randrange(1, p) for _ in range(3))
    F = C.spec(pt)
    for j in C.ROWS:
        d = {}
        for mon, c in raw['stage10']['polys'][j]:
            e = tuple(mon[i] for i in ix); a = tuple(mon[i] for i in ip)
            d[e] = (d.get(e, 0) + int(Fraction(c)) * pow(pt[0], a[0], p) * pow(pt[1], a[1], p) * pow(pt[2], a[2], p)) % p
        d = {e: v for e, v in d.items() if v}
        assert d == F[j], (pt, j)
    print('point', pt, 'specialisation identical for rows', C.ROWS)
for k in range(6):
    pt = tuple(rnd.randrange(1, p) for _ in range(3))
    t = time.time()
    r = C.work(pt)
    print('work', pt, r[1], r[2], '%.2f s' % (time.time() - t))
