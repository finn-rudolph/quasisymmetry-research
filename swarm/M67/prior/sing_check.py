"""M67: second engine for the I24 census (i24_census.py): Singular vdim(std(.)) on the same specialised systems.
Independent of the census's code path: CORE10 read from the raw JSON (sha256 printed), specialised in pure Python,
written as Singular text here (no qslib, no msolve, no numpy).  Points: every point listed in the census log as a
tripA / tripB / quad hit, NPAIR pair hits and NUNIT non-hit points drawn at random (seeded), each with its sign
mirror -(h, g, s) (K55: must give the same vdims).  For each point: vdim of stage9, pair, tripA, tripB, quad
(vdim 0 = unit ideal, -1 = positive-dimensional).
usage: swarm/sw run M67 swarm/M67/prior/sing_check.py p CENSUS_LOG NPAIR NUNIT seed
Last updated 2026-11-22 by the brief writer of M67 (Claude Opus 5.5)"""
import sys, os, re, ast, random, gzip, json, hashlib, subprocess, time
from fractions import Fraction
p, log, npair, nunit, seed = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
blob = open(os.path.join(ROOT, 'rounds/R8/cluster_out/M43_CORE10/coresym_L10.json.gz'), 'rb').read()
print('CORE10 sha256', hashlib.sha256(blob).hexdigest())
raw = json.loads(gzip.decompress(blob).decode())
X = ('s1v', 's2v', 'nr2', 'nr3', 'ni2')
ix = [raw['names'].index(v) for v in X]; ip = [raw['names'].index(v) for v in ('h0', 'g0', 's0')]
POLY = {}
for j in (0, 1, 2, 3, 4, 5, 6, 8, 9):
    POLY[j] = [(tuple(m[i] for i in ix), tuple(m[i] for i in ip), Fraction(c)) for m, c in raw['stage10']['polys'][j]]
    assert all(c.denominator == 1 for _, _, c in POLY[j])
SYS = (('stage9', (0, 1, 2, 3, 4)), ('pair', (0, 1, 2, 3, 4, 5, 8)), ('tripA', (0, 1, 2, 3, 4, 5, 8, 6)),
       ('tripB', (0, 1, 2, 3, 4, 5, 8, 9)), ('quad', (0, 1, 2, 3, 4, 5, 8, 6, 9)))


def stext(j, pt):
    d = {}
    for e, a, c in POLY[j]:
        d[e] = (d.get(e, 0) + int(c) * pow(pt[0], a[0], p) * pow(pt[1], a[1], p) * pow(pt[2], a[2], p)) % p
    terms = ['%d%s' % (v, ''.join('*%s^%d' % (n, k) for n, k in zip(X, e) if k)) for e, v in sorted(d.items()) if v]
    return '+'.join(terms) if terms else '0'


def check(pt):
    L = ['ring r = %d, (%s), dp;' % (p, ','.join(X))]
    for j in POLY:
        L.append('poly f%d = %s;' % (j, stext(j, pt)))
    for name, rows in SYS:
        L.append('ideal I_%s = %s; print("VD %s " + string(vdim(std(I_%s))));'
                 % (name, ','.join('f%d' % j for j in rows), name, name))
    L.append('print("END");')
    L.append('quit;')
    r = subprocess.run(['Singular', '-q', '--no-rc'], input='\n'.join(L), capture_output=True, text=True, timeout=1200)
    out = r.stdout.splitlines()
    bad = [l for l in out if l.lstrip().startswith('?') or 'error' in l.lower()] + \
          ([] if out and out[-1] == 'END' else ['no END line'])
    vd = {l.split()[1]: int(l.split()[2]) for l in out if l.startswith('VD ')}
    return vd, bad


txt = open(log).read()
lists = {}
for name, pt in re.findall(r'^LIST (\w+) (\(\d+, \d+, \d+\))', txt, re.M):
    lists.setdefault(ast.literal_eval(pt), []).append(name)
pairhits = [ast.literal_eval(m) for m in re.findall(r'^HIT (\(\d+, \d+, \d+\))', txt, re.M)]
rnd = random.Random(seed)
extra = rnd.sample([q for q in pairhits if q not in lists], min(npair, len([q for q in pairhits if q not in lists])))
hs = set(pairhits)
units = []
while len(units) < nunit:
    q = (rnd.randrange(1, (p - 1) // 2 + 1), rnd.randrange(1, p), rnd.randrange(1, p))
    if q not in hs and q not in units:
        units.append(q)
print('points: %d triple/quad hits, %d other pair hits, %d census non-hits (each with its mirror)'
      % (len(lists), len(extra), len(units)))
for kind, group in (('listed', sorted(lists)), ('pairhit', extra), ('nonhit', units)):
    for pt in group:
        mpt = tuple((-c) % p for c in pt)
        t = time.time()
        a, ba = check(pt)
        b, bb = check(mpt)
        print('%s %s %s | mirror %s %s | same %s | %s%s %.0fs' % (kind, pt, a, mpt, b, a == b, lists.get(pt, ''),
              (' SINGULAR-ERRORS ' + str(ba + bb)) if ba or bb else '', time.time() - t), flush=True)
