"""M132: merge the slice JSONs of census_slice.py. Usage: python census_merge.py OUTDIR NSLICES
Prints: slices present, total Killing grid points (positive control: all survive?), survivors after each stage,
first-failure counts of the non-Killing survivors (Hurwitz orders 14..30), and every non-Killing survivor of ALL
orders <= 30 with its helical flag (|K|^2 constant to order 12 along the orbit)."""
import json, sys
from collections import Counter, defaultdict
from pathlib import Path
out, ns = Path(sys.argv[1]), int(sys.argv[2])
files = sorted(out.glob('slice_*.json'), key=lambda f: int(f.stem.split('_')[1]))
have = {int(f.stem.split('_')[1]) for f in files}
print('slices present: %d of %d%s' % (len(have), ns, '' if len(have) == ns else ' (INCOMPLETE: missing %s)' %
                                         sorted(set(range(ns)) - have)[:20]))
kill, allok, hist, ff, surv, p, tw = 0, True, defaultdict(lambda: [0, 0]), Counter(), [], None, 0
for f in files:
    d = json.loads(f.read_text())
    p = d['p']
    tw = d.get('twist', 0)
    kill += d['killing_grid_points']
    allok &= d['killing_all_survive']
    for name, n, k in d['hist']:
        hist[name][0] += n; hist[name][1] += k
    ff.update({k: v for k, v in d.get('first_fail_counts', {}).items()})
    surv += d.get('survivors_all_orders', [])
print('p = %s%s: Killing grid points %d, all survive N_2..N_12: %s' % (p, ' TWISTED (nu = %s)' % tw if tw else '', kill, allok and bool(files)))
for name, (n, k) in hist.items():
    print('  %-24s survivors %12d  Killing %10d  non-Killing %10d' % (name, n, k, n - k))
print('non-Killing survivors of N_2..N_12, first failing Hurwitz order (None = survives all <= 30):', dict(ff))
print('NON-KILLING SURVIVORS OF ALL ORDERS <= 30: %d' % len(surv))
for s in surv:
    print('  ', s)
print('of which NOT helical: %d' % sum(1 for s in surv if not s['helical']))
