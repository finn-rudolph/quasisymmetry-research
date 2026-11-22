"""Referee of M65: cost of one census point for I24 (triples / quadruples of CORE10's informative stage-10 rows).
At random (h0, g0, s0) in F_p^3 with h0 g0 s0 != 0: msolve -g 1 on the specialised stage-9 core core[0..4] alone, on
core[0..4] + core[5, 6, 8] (= F2, F1 and one more combination of F1..F4: the triple of M65's certified real zero) and
on core[0..4] + core[5, 6, 8, 9] (span F1..F4 by M63 REVIEW verdict 9, CLAIM). Prints answer kind and wall time.
usage: ref_i24_timing.py p npoints seed WORKDIR"""
import sys, os, time, random, gzip, json, hashlib
from fractions import Fraction
sys.path.insert(0, os.getcwd())
from qslib.msolve import write_input, run_msolve
p, n, seed, work = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
blob = open('rounds/R8/cluster_out/M43_CORE10/coresym_L10.json.gz', 'rb').read()
assert hashlib.sha256(blob).hexdigest() == '6760dd27f98399b3f26b4f9214f85a58dd462213735fbdfc1db3661bd7461063'
raw = json.loads(gzip.decompress(blob).decode())
X = ('s1v', 's2v', 'nr2', 'nr3', 'ni2'); PAR = ('h0', 'g0', 's0')
ix = [raw['names'].index(v) for v in X]; ip = [raw['names'].index(v) for v in PAR]
core = []
for P in raw['stage10']['polys']:
    d = {}
    for mon, c in P:
        d.setdefault(tuple(mon[i] for i in ix), {})[tuple(mon[i] for i in ip)] = int(Fraction(c))
    core.append(d)
rnd = random.Random(seed)
def spec(q, pt):
    out = {}
    for e, cp in q.items():
        v = sum(c * pow(pt[0], a[0], p) * pow(pt[1], a[1], p) * pow(pt[2], a[2], p) for a, c in cp.items()) % p
        if v:
            out[e] = v
    return out
for k in range(n):
    pt = tuple(rnd.randrange(1, p) for _ in range(3))
    res = []
    for name, rows in (('stage9', ()), ('triple 5,6,8', (5, 6, 8)), ('quad 5,6,8,9', (5, 6, 8, 9))):
        polys = [spec(core[j], pt) for j in list(range(5)) + list(rows)]
        f = os.path.join(work, 'i24_%d_%d_%s.ms' % (p, k, name.split()[0]))
        write_input(f, polys, p, X)
        t = time.time()
        r = run_msolve(f, mode='g1', timeout=600, threads=1)
        res.append('%s: %s %.2fs' % (name, r.answer.status, time.time() - t))
    print('p = %d, point %s: %s' % (p, pt, '; '.join(res)), flush=True)
