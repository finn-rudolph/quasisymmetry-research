"""M70: summary of census_et.py output files (one or more jsonl files of the same prime and plane).
usage: census_report.py FILE [FILE ...]"""
import sys, json
recs = []
for f in sys.argv[1:]:
    recs += [json.loads(l) for l in open(f)]
pts = len(recs)
err = [r for r in recs if 'error' in r]
ok = [r for r in recs if 'error' not in r]
p = ok[0]['p'] if ok else None
H = [r for r in ok if r['H']]
ET = [r for r in ok if r['ET']]
nonred = [r for r in ok if r.get('nonred')]
from collections import Counter
vd = Counter(r['npts'] for r in ok)
free_mismatch = [(r['h'], r['g'], r['s']) for r in H for o in r['H'] for fc in o['free_checks'] if [fc[0], fc[1], fc[2], fc[3]] != [o['rC'], o['rM'], o['dpi'], o['vin']]]
print('p = %s: %d points (%d errors); vdim distribution %s; points with a non-reduced orbit (not tested): %d' % (p, pts, len(err), dict(vd.most_common(6)), len(nonred)))
print('H (some jet with dim Pi > 0): %d points = %.2f p per p^2 points of the plane (x p: %.2f)' % (len(H), len(H) / pts * p * p / p if pts else 0, len(H) / pts * p if pts else 0))
print('   orbit degrees at H points: %s; rank patterns (rC, rM, dpi): %s' % (Counter(o['deg'] for r in H for o in r['H']), Counter((o['rC'], o['rM'], o['dpi']) for r in H for o in r['H'])))
print('E_T (some jet with v in Pi): %d points: %s' % (len(ET), [(r['h'], r['g'], r['s'], [(o['deg'], o['rC'], o['rM']) for o in r['ET']]) for r in ET]))
print('free-coordinate checks (K45): %d H orbits tested twice at random free values; mismatches: %s' % (sum(len(r['H']) for r in H), free_mismatch or 'none'))
print('mean seconds per point: %.2f' % (sum(r['sec'] for r in ok) / max(1, len(ok))))
