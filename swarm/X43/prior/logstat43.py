# Last updated 2026-11-26 16:53 by the prior-art check X43 (Claude Opus 5.5)
"""X43: statistics of an msolve -v 2 log (msolve master/0.11): overall elapsed and CPU seconds, max degree of the F4
rounds, new elements (sum), zero reductions, the largest matrix. usage: logstat43.py LOG [LOG ...]"""
import re, sys
for path in sys.argv[1:]:
    t = open(path, errors='replace').read()
    m = re.search(r'msolve overall time\s+(\S+) sec \(elapsed\) /\s+(\S+) sec \(cpu\)', t)
    rows = re.findall(r'^\s*(\d+)\s+\d+\s+\d+\s+(\d+) x (\d+)\s+\S+\s+(\d+) new\s+(\d+) zero', t, re.M)
    degs = [int(r[0]) for r in rows]; new = sum(int(r[3]) for r in rows); zero = sum(int(r[4]) for r in rows)
    big = max(rows, key=lambda r: int(r[1]) * int(r[2])) if rows else None
    print('%-40s wall %8s  cpu %8s  rounds %5d  maxdeg %3s  new %6d  zero %7d  largest %s' % (
        path.split('/')[-1].replace('.ms.log', ''), m.group(1) if m else 'unf.', m.group(2) if m else '-', len(rows),
        max(degs) if degs else '-', new, zero, ('%s x %s' % (big[1], big[2])) if big else '-'))
