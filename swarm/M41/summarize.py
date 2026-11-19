"""M41: summary of census output files (JSON lines from census.py).
usage (repository root): python swarm/M41/summarize.py FILE... [--by-file]
Prints per file group (or per file): points, routes, non-unit points (HITS) with their records, NOANS / errors,
the stage-9 degrees seen (calibration), mean seconds per point."""
import sys, json, collections, re

files = [f for f in sys.argv[1:] if not f.startswith('--')]
by_file = '--by-file' in sys.argv


def summary(name, fs):
    n, routes, hits, noans, errs, d9, tsum = 0, collections.Counter(), [], [], [], collections.Counter(), 0.0
    seen = set()
    for f in fs:
        for line in open(f):
            try:
                r = json.loads(line)
            except ValueError:
                continue
            pt = tuple(r['pt'])
            if pt in seen:
                continue
            seen.add(pt)
            n += 1
            routes[r.get('r')] += 1
            tsum += r.get('t', 0)
            if 'err' in r:
                errs.append(r)
                continue
            vals = set(r['res'].values())
            if 'NOT' in vals:
                hits.append(r)
            elif 'NOANS' in vals:
                noans.append(r)
            if 'deg9' in r:
                m = re.search(r'vdim (\S+),', r['deg9'])
                d9[m.group(1) if m else 'unit'] += 1
    print('%s: %d points, routes %s, HITS %d, NOANS %d, errors %d, deg9 %s, %.2f s/point' % (
        name, n, dict(routes), len(hits), len(noans), len(errs), dict(d9), tsum / max(n, 1)))
    for r in hits + noans + errs:
        print('   ', json.dumps(r, separators=(',', ':'))[:300])


if by_file:
    for f in files:
        summary(f, [f])
else:
    groups = collections.defaultdict(list)
    for f in files:
        groups[re.sub(r'\.\d+-of-\d+\.txt$', '', f)].append(f)
    for g, fs in sorted(groups.items()):
        summary(g, fs)
