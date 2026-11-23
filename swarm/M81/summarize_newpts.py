"""M81: summary of the certification of the new real points over h = 1 (crossings of the arcs with h = 1 at real points
not in M79's union; refine.py with M81_H1=1).  usage: summarize_newpts.py NEWPTS.jsonl ARGS.txt > log"""
import sys, json, math
import numpy as np
from collections import Counter
R = [json.loads(l) for l in open(sys.argv[1])]
A = [l.split() for l in open(sys.argv[2])]
print('# %s: %d records (of %d requested crossings)' % (sys.argv[1], len(R), len(A)))
tgt = {(int(a[0]), a[1], int(a[2])): (float(a[4]), float(a[5])) for a in A}
ok = [r for r in R if r.get('et_pass') and r.get('h') == 1.0]
print('E_T certified at h = 1 exactly: %d; D_ell sign on the box: %s' % (len(ok), dict(Counter(r.get('dell') for r in ok))))
d = []
for r in ok:
    g0, s0 = tgt[(r['index'], r['direction'], r['step'])]
    d.append(max(abs(r['g'] - g0) / max(abs(g0), 1), abs(r['s'] - s0) / max(abs(s0), 1)))
print('certified (g, s) against the crossing recorded by the arc: max scaled distance %.1e' % max(d))
P = np.array([[r['g'], r['s']] for r in ok])
dup = 0
for i in range(len(P)):
    for j in range(i):
        if np.max(np.abs(P[i] - P[j]) / np.maximum(np.abs(P[j]), 1)) < 1e-6:
            dup += 1
            break
print('pairwise distinct (scaled distance >= 1e-6): %d of %d' % (len(P) - dup, len(P)))
ex = [r for r in ok if r.get('excluded')]
print('stage 10 excludes (CORE10 Krawczyk PASS, (nr2, ni2) overlap, >= 1 certified row): %d of %d; all five rows '
      'certified at %d' % (len(ex), len(ok), sum(1 for r in ok if r.get('certified_rows') == 5)))
for r in ok:
    if not r.get('excluded') or r.get('certified_rows') != 5:
        print('   index %d %s step %d: %s' % (r['index'], r['direction'], r['step'], {k: r.get(k) for k in ('c10_krawczyk', 'match_overlap', 'certified_rows', 'signs', 'c10_error')}))
if ex:
    L = np.array([[w['log10rel'] for w in r['rows']] for r in ex])
    N = L.max(axis=1)
    print('log10 N: min %.2f, median %.2f, max %.2f; match digits min %.0f' % (N.min(), np.median(N), N.max(),
          min(min(-math.log10(max(r['match_nr2'], 1e-300)), -math.log10(max(r['match_ni2'], 1e-300))) for r in ex)))
    print('sign patterns: %d distinct' % len(set(r['signs'] for r in ex)))
    print('# per point: start, direction, step, g, s (certified box midpoint, float64), signs, log10 rho of core[8], [5], [9], [6], [17]')
    for r, n in sorted(zip(ex, N), key=lambda t: t[0]['g']):
        print('%6d %-5s %5d %+.12f %+.12f %s %s' % (r['index'], r['direction'], r['step'], r['g'], r['s'], r['signs'],
              ' '.join('%7.2f' % w['log10rel'] for w in r['rows'])))
