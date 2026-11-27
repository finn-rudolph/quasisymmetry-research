"""M88: compress an msolve -v 2 log (F4 table) into a small profile, standard library only (runs on the cluster).
Last updated 2026-11-25 08:55 by M88 (Claude Opus 5.5)

usage: python3 swarm/M88/cluster/f4prof.py LOG [--bin SECONDS] > profile.txt
  LOG may be appended across DMTCP segments (lines "== segment N: launch|restore on <host> <date>" are kept as
  markers; a restored segment continues the same F4 table).
Prints one row per bin of F4 real time (default 1800 s; a new bin also at every degree maximum reached and at every
segment marker): cumulative real time, rounds, the degree range of the bin, pairs selected, the pair list at the end
of the bin and its maximum, the largest matrix (rows x cols) in the bin, new elements and zero reductions; then the
totals, the largest matrix overall, and msolve's TIMINGS and COMPUTATIONAL DATA blocks if present.
"""
import re
import sys

ROW = re.compile(r'^\s*(\d+)\s+(\d+)\s+(\d+)\s+(\d+) x (\d+)\s+([\d.]+)%\s+(\d+) new\s+(\d+) zero\s+([\d.]+) \|\s*([\d.]+)')


def main():
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    path = args[0]
    binsec = float(args[args.index('--bin') + 1]) if '--bin' in args else 1800.0
    out = []
    tot = dict(rounds=0, sel=0, new=0, zero=0, t=0.0, cpu=0.0)
    big = None
    maxdeg = 0
    cur = None
    tail = []
    in_tail = False

    def flush():
        nonlocal cur
        if cur:
            out.append('%9.0f %7d  %3d-%-3d %9d %9d %9d %8d x %-8d %8d %8d' % (
                cur['t_end'], cur['rounds'], cur['dmin'], cur['dmax'], cur['sel'], cur['pairs_end'],
                cur['pairs_max'], cur['mat'][0], cur['mat'][1], cur['new'], cur['zero']))
        cur = None

    with open(path, errors='replace') as fh:
        for line in fh:
            if '== segment' in line:   # a marker; after a kill it may follow a cut log line (drivers before M105)
                flush()
                out.append('# ' + line[line.index('== segment'):].strip())
                continue
            if 'TIMINGS' in line or 'COMPUTATIONAL DATA' in line:
                in_tail = True
            if in_tail:
                if line.strip():
                    tail.append(line.rstrip())
                if line.startswith('msolve overall time'):
                    in_tail = False
                continue
            if line.startswith(('Grobner basis has', 'No solution', 'reduce final basis')):
                tail.append(line.rstrip())
                continue
            m = ROW.match(line)
            if not m:
                continue
            d, sel, pairs, r, c, dens, new, zero, tr, tc = m.groups()
            d, sel, pairs, r, c, new, zero = int(d), int(sel), int(pairs), int(r), int(c), int(new), int(zero)
            tr, tc = float(tr), float(tc)
            tot['rounds'] += 1; tot['sel'] += sel; tot['new'] += new; tot['zero'] += zero
            tot['t'] += tr; tot['cpu'] += tc
            if big is None or r * c > big[0] * big[1]:
                big = (r, c, d, tot['t'])
            newmax = d > maxdeg
            maxdeg = max(maxdeg, d)
            if cur is None or newmax or tot['t'] - cur['t_start'] >= binsec:
                flush()
                cur = dict(t_start=tot['t'] - tr, t_end=0.0, rounds=0, dmin=d, dmax=d, sel=0, pairs_end=0,
                           pairs_max=0, mat=(0, 0), new=0, zero=0)
            cur['t_end'] = tot['t']; cur['rounds'] += 1
            cur['dmin'] = min(cur['dmin'], d); cur['dmax'] = max(cur['dmax'], d)
            cur['sel'] += sel; cur['pairs_end'] = pairs; cur['pairs_max'] = max(cur['pairs_max'], pairs)
            if r * c > cur['mat'][0] * cur['mat'][1]:
                cur['mat'] = (r, c)
            cur['new'] += new; cur['zero'] += zero
    flush()
    print('F4 profile of %s (bins of %.0f s of F4 real time; a new bin at each new maximal degree)' % (
        path.split('/')[-1], binsec))
    print('%9s %7s  %-7s %9s %9s %9s %19s %8s %8s' % ('t_real', 'rounds', 'deg', 'sel', 'pairs', 'pairs_mx',
                                                     'largest matrix', 'new', 'zero'))
    print('\n'.join(out))
    print('totals: %d rounds, %d pairs selected, %d new, %d zero reductions, F4 real %.0f s, cpu %.0f s, max degree %d'
          % (tot['rounds'], tot['sel'], tot['new'], tot['zero'], tot['t'], tot['cpu'], maxdeg))
    if big:
        print('largest matrix: %d x %d at degree %d, F4 real time %.0f s' % big)
    if tail:
        print('\n'.join(tail[:60]))


if __name__ == '__main__':
    main()
