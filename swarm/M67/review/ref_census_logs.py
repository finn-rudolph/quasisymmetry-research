"""Referee of M67 (cluster-result check of M67/CENQ): an independent parser of the census logs.
Cluster logs (p = 53..113, rounds/R10/cluster_out/M67_CENQ/): sacct state, exit code, restarts; the command line of
submit_cenq.sh; header; progress lines; '# done' with the point count (p-1)/2 (p-1)^2 and 0 msolve failures; rc=0; no
FAIL line; every HIT line (statuses unit/basis only, the quadruple present iff a triple is not unit, the drop planes
recomputed); SUMMARY, LIST and vdim lines recomputed from the HIT lines. Prior-art logs (p = 29..47, swarm/M67/prior/)
the same way (local runs: no sacct, no rc line). Then the totals, and the share of hits in the escape locus D (stage-9
vdim < 536) at the 19 good primes, pair hits against triple hits.
usage: python3 swarm/M67/review/ref_census_logs.py   (from the repository root; seconds)
Last updated 2026-11-22 14:30 by the referee of M67's census (Claude Opus 5.5)"""
import ast, os, re
from collections import Counter
from math import comb
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
CL = os.path.join(ROOT, 'rounds', 'R10', 'cluster_out', 'M67_CENQ')
PRI = os.path.join(ROOT, 'swarm', 'M67', 'prior')
NEW = [53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113]
JOBS = dict(zip(NEW, range(30083361, 30083376)))
OLD = [29, 31, 37, 41, 43, 47]
BAD = (29, 41)


def drops(pt, p):
    h, g, s = pt
    out = []
    if (h - s) % p == 0: out.append('h=s')
    if (4 * h + 5 * g) % p == 0: out.append('4h+5g=0')
    if (g - 2 * h) % p == 0: out.append('g=2h')
    if (2 * h + s) % p == 0: out.append('2h+s=0')
    return out


def check(p, path, cluster):
    txt = open(path).read()
    L = txt.split('\n')
    N = (p - 1) // 2 * (p - 1) ** 2
    pr, info = [], ''
    if cluster:
        j = JOBS[p]
        sac = [l for l in L if l.startswith('%d|' % j)][0].split('|')
        bat = [l for l in L if l.startswith('%d.batch|' % j)][0].split('|')
        if sac[3] != 'COMPLETED' or sac[4] != '0:0' or sac[9] != '0': pr.append(('sacct', sac[3], sac[4], sac[9]))
        cmd = [l for l in L if l.startswith('host ')]
        want = ('export OMP_NUM_THREADS=1; W=/tmp/m67_cenq_${SLURM_JOB_ID}_%d; python3 swarm/M67/prior/i24_census.py '
                '%d 32 $W; rc=$?; rm -rf $W; exit $rc' % (p, p))
        if len(cmd) != 1 or not cmd[0].endswith(': ' + want): pr.append(('command line', cmd))
        rc = [l for l in L if l.startswith('rc=')]
        if len(rc) != 1 or not rc[0].startswith('rc=0 '): pr.append(('rc', rc))
        info = 'job %d %s %s elapsed %s node %s MaxRSS(batch) %s' % (j, sac[3], sac[4], sac[5], sac[10], bat[13])
    nw = 32 if cluster else 4
    head = '# M67 I24 census, p = %d, h0 in 1..%d, g0, s0 in 1..%d: %d points, %d workers' % (p, (p - 1) // 2, p - 1, N, nw)
    if [l for l in L if l.startswith('# M67 I24 census')] != [head]: pr.append(('header',))
    prog = [int(re.match(r'# (\d+) / ', l).group(1)) for l in L if re.match(r'# \d+ / \d+ points', l)]
    if prog != list(range(1000, N + 1, 1000)): pr.append(('progress', prog[-2:]))
    done = [l for l in L if l.startswith('# done:')]
    m = re.match(r'# done: (\d+) points in (\d+) s; msolve failures \(no answer twice\): (\d+)$', done[0]) if len(done) == 1 else None
    if not m or int(m.group(1)) != N or m.group(3) != '0': pr.append(('done', done))
    if any(l.startswith('FAIL') for l in L): pr.append(('FAIL lines',))
    hits = []
    for l in L:
        if l.startswith('HIT '):
            mm = re.match(r'HIT (\(\d+, \d+, \d+\)) (\{.*\})$', l)
            hits.append((ast.literal_eval(mm.group(1)), ast.literal_eval(mm.group(2))))
    if len({h[0] for h in hits}) != len(hits): pr.append(('duplicate hits',))
    for pt, r in hits:
        h, g, s = pt
        if not (1 <= h <= (p - 1) // 2 and 1 <= g < p and 1 <= s < p): pr.append(('range', pt))
        if r['pair'] [0] != 'basis': pr.append(('pair', pt))
        for k in ('stage9', 'tripA', 'tripB') + (('quad',) if 'quad' in r else ()):
            st, vd = r[k]
            if not ((st == 'unit' and vd == 0) or (st == 'basis' and isinstance(vd, int) and vd > 0)): pr.append(('status', k, pt))
        if (r['tripA'][0] != 'unit' or r['tripB'][0] != 'unit') != ('quad' in r): pr.append(('quad presence', pt))
        if r['drops'] != drops(pt, p): pr.append(('drops', pt))
    sel = {'pair': hits, 'tripA': [x for x in hits if x[1]['tripA'][0] != 'unit'],
           'tripB': [x for x in hits if x[1]['tripB'][0] != 'unit'],
           'quad': [x for x in hits if x[1].get('quad', ('unit',))[0] != 'unit']}
    S = {}
    for l in L:
        mm = re.match(r'SUMMARY (\w+)\s+hits: (\d+) \(half\) = (\d+) \(all F_p\^3 with hgs != 0\); vdim-536 and off the 4 '
                      r'drop planes: (\d+); drop planes or vdim != 536: (\d+)$', l)
        if mm: S[mm.group(1)] = tuple(int(x) for x in mm.groups()[1:])
    for k, v in sel.items():
        g = sum(1 for _, r in v if r['stage9'][1] == 536 and not r['drops'])
        if S.get(k) != (len(v), 2 * len(v), g, len(v) - g): pr.append(('SUMMARY', k))
        if k != 'pair' and sum(1 for l in L if l.startswith('LIST %s ' % k)) != len(v): pr.append(('LIST', k))
    vl = [l for l in L if l.startswith('# pair-hit vdims')]
    if len(vl) != 1 or ast.literal_eval(vl[0].split(': ', 1)[1]) != sorted((r['pair'][1], r['stage9'][1]) for _, r in hits):
        pr.append(('vdim line',))
    return N, int(m.group(2)) if m else -1, hits, sel, pr, info


tot = Counter(); allpr = []; good = []
for cluster, primes in ((False, OLD), (True, NEW)):
    print('== %s' % ('cluster logs (CENQ)' if cluster else 'prior-art logs (local, 4 workers)'))
    sub = Counter()
    for p in primes:
        path = os.path.join(CL, 'M67_%d.txt' % JOBS[p]) if cluster else os.path.join(PRI, 'census_p%d.txt' % p)
        N, secs, hits, sel, pr, info = check(p, path, cluster)
        allpr += [(p,) + x for x in pr]
        s9 = Counter(r['stage9'][1] for _, r in hits)
        print('p=%3d N(half)=%7d %5d s %s | pair %2d (p/2 = %.1f) pair vdims %s stage-9 vdims %s | tripA %d tripB %d '
              'quad tested %d quad hits %d | problems %d' % (p, N, secs, info, len(hits), p / 2,
              sorted({r['pair'][1] for _, r in hits}), dict(sorted(s9.items())), len(sel['tripA']), len(sel['tripB']),
              sum(1 for _, r in hits if 'quad' in r), len(sel['quad']), len(pr)))
        for k in ('tripA', 'tripB'):
            for pt, r in sel[k]:
                print('      %s %s stage-9 vdim %d drops %s, %s vdim %d, quad %s' % (k, pt, r['stage9'][1], r['drops'], k,
                      r[k][1], r['quad']))
        for k, v in sel.items():
            sub[k] += len(v)
        sub['N'] += N; sub['quad tested'] += sum(1 for _, r in hits if 'quad' in r)
        if p not in BAD:
            good.append((p, hits, sel))
    print('   subtotal (half): %s; full F_p^3 points %d' % (dict(sub), 2 * sub['N']))
    tot.update(sub)
print('== all 21 primes (half): %s; full F_p^3 points %d' % (dict(tot), 2 * tot['N']))
pairN = sum(len(h) for _, h, _ in good)
pairD = sum(1 for _, h, _ in good for _, r in h if r['stage9'][1] < 536)
q = pairD / pairN
print('== escape locus D (stage-9 vdim < 536) at the 19 good primes: pair hits %d, in D %d (%.3f)' % (pairN, pairD, q))
for k in ('tripA', 'tripB'):
    v = [(p, pt, r) for p, _, sel in good for pt, r in sel[k]]
    n, d = len(v), sum(1 for _, _, r in v if r['stage9'][1] < 536)
    tail = sum(comb(n, i) * q ** i * (1 - q) ** (n - i) for i in range(d, n + 1))
    print('   %s hits %d, in D %d; binomial tail P(>= %d of %d | %.3f) = %.4f; primes with a hit: %d of 21' % (
        k, n, d, d, n, q, tail, len({p for p, _, _ in v} | ({41} if k == 'tripA' else set()))))
print('PROBLEMS:', allpr if allpr else 'none')
