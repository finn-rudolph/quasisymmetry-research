"""M81: the same half-arcs with the relaxed CORE10 continuation (local run) and with full convergence (M81_FULLCONV=1):
per half-arc minimum of N and the number of net sign changes.  usage: compare_arcs.py RELAXED.jsonl FULL.jsonl"""
import sys, json, math
import numpy as np
A = {json.loads(l)['index']: json.loads(l) for l in open(sys.argv[1])}
B = [json.loads(l) for l in open(sys.argv[2])]
rows = []
for b in B:
    if 'covered_by' in b or b['index'] not in A or 'covered_by' in A[b['index']]:
        continue
    a = A[b['index']]
    for d in ('plus', 'minus'):
        if a[d].get('best') and b[d].get('best') and a[d]['steps'] == b[d]['steps']:
            rows.append((b['index'], d, math.log10(a[d]['best']['N']), math.log10(b[d]['best']['N']),
                         a[d]['best']['h'], b[d]['best']['h'], a[d]['end'], b[d]['end']))
print('# %s vs %s: %d half-arcs with the same path (same step count)' % (sys.argv[1], sys.argv[2], len(rows)))
la = np.array([r[2] for r in rows]); lb = np.array([r[3] for r in rows])
for lo, hi in ((-99, -14), (-14, -12), (-12, -11), (-11, -9), (-9, 0)):
    m = (lb >= lo) & (lb < hi)
    if m.sum():
        print('full-convergence min log10 N in [%d, %d): %3d half-arcs; |difference| median %.2f, max %.2f' % (
            lo, hi, m.sum(), np.median(np.abs(la[m] - lb[m])), np.max(np.abs(la[m] - lb[m]))))
print('per half-arc minimum with full convergence: log10 min %.2f, median %.2f (relaxed: min %.2f, median %.2f)' % (
    lb.min(), np.median(lb), la.min(), np.median(la)))
for r in sorted(rows, key=lambda r: r[3])[:8]:
    print('  start %6d %-5s relaxed %.2f at h %.4f, full %.2f at h %.4f' % (r[0], r[1], r[2], r[4], r[3], r[5]))
