"""M40: summary of a census file (runs/census_*.jsonl).  usage: census_report.py FILE [--all]"""
import sys, json, collections
recs = [json.loads(l) for l in open(sys.argv[1])]
p = recs[0]['p']
cnt = collections.Counter()
drops, fails, errs, bnon, mult = [], [], [], [], []
for r in recs:
    if 'error' in r:
        errs.append(r); continue
    key = tuple((n, ch['status'], ch['npts']) for n, ch in r['charts'].items())
    cnt[key] += 1
    for n, ch in r['charts'].items():
        for o in ch['orbits']:
            if 'note' in o:
                mult.append((r['h'], r['g'], r['s'], n, o['deg'], o['mult']))
            elif o['dpi'] != 0:
                drops.append((r['h'], r['g'], r['s'], n, o['deg'], o['rC'], o['rM'], o['dpi'], o['vin'], o['q0'], o['uy0']))
        if n == 'B' and ch['status'] != 'empty':
            bnon.append((r['h'], r['g'], r['s'], ch['status'], ch['npts'], [(o.get('deg'), o.get('rC'), o.get('rM'), o.get('q0'), o.get('uy0')) for o in ch['orbits']]))
    if not r['pass']:
        fails.append((r['h'], r['g'], r['s']))
print('%d points, p = %d' % (len(recs), p))
print('chart counts (status, points): number of slices')
for k, v in sorted(cnt.items(), key=lambda kv: -kv[1]):
    print('   ', k, ':', v)
if '--all' in sys.argv:
    com = cnt.most_common(1)[0][0]
    for r in recs:
        if 'error' in r:
            continue
        key = tuple((n, ch['status'], ch['npts']) for n, ch in r['charts'].items())
        if key != com:
            print('    non-generic count at (%s,%s,%s): %s' % (r['h'], r['g'], r['s'], key))
print('rank drops (h, g, s, chart, orbit degree, rC, rM, dim pi(ker), v in pi(ker), q=0, uy=0): %d' % len(drops))
for d in drops:
    print('   ', d)
print('chart B non-empty: %d' % len(bnon))
for d in bnon:
    print('   ', d)
print('multiple roots (not evaluated): %d' % len(mult), mult[:20])
print('errors: %d' % len(errs), [(r['h'], r['g'], r['s'], r['error'][:80]) for r in errs][:10])
print('slices that FAIL (R): %d' % len(fails), fails[:40])
