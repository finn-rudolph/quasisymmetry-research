"""M100: tables from the pcounts.py logs in swarm/M100/runs/ (python swarm/M100/summarize.py [prefix ...]).

For each log and stage 8..LTOP: coordinates S, rows R, rank with the parameters fixed r_c, rank with the stratum's
parameter directions r_P, the slice fibre S - r_c, the overdetermination on a slice R - r_c, and the expected
dimension of the failure locus in the parameter space of the stratum (dimension d = number of tangent directions):
    d + r_c - R   if R > r_c (the slice map is not dominant: 0 must lie in its image, R - r_c conditions),
    d             if R = r_c (dominant: solutions over every parameter point; 'all').
Heuristic (rules/COMMON.md): the generic-rank count, one random point per log.
"""
import os
import re
import sys

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'runs')
ROW = re.compile(r'^\s*(\d+) \|\s*(\d+) \|\s*(\d+) \| (.*?) \|\s*(\d+) \|\s*(\d+) \|\s*(\d+) \(\+(\d+)\) \|\s*(\d+) \(\+(\d+)\) \|'
                 r'\s*(\d+) \(\+(\d+)\) \|\s*(\d+) \|\s*(\d+) \|\s*(\d+)(?: \|\s*(\d+))?')


def parse(path):
    head, rows = None, {}
    for line in open(path):
        if line.startswith('M100 pcounts'):
            head = line.strip()
        m = ROW.match(line)
        if m:
            g = m.groups()
            L = int(g[0])
            rows[L] = dict(R=int(g[2]), new=g[3], S=int(g[4]), rc=int(g[5]), rK=int(g[6]), rF=int(g[8]),
                           rP=int(g[10]), idle=None if g[15] is None else int(g[15]))
    d = int(re.search(r'tangent dim (\d+)', head).group(1)) if head else None
    return head, d, rows


def main():
    pref = sys.argv[1:] or ['']
    files = sorted(f for f in os.listdir(HERE) if f.endswith('.txt') and any(f.startswith(p) for p in pref))
    for f in files:
        head, d, rows = parse(os.path.join(HERE, f))
        if not rows:
            print('%s: no table (unfinished?)' % f)
            continue
        cells = []
        for L in sorted(rows):
            if L < 8:
                continue
            r = rows[L]
            over = r['R'] - r['rc']
            fail = 'all' if over == 0 else str(d - over)
            cells.append('%d: S%d R%d rc%d rP%d fib%d ov%d fail %s%s' % (
                L, r['S'], r['R'], r['rc'], r['rP'], r['S'] - r['rc'], over, fail,
                '' if r['idle'] is None else ' idle%d' % r['idle']))
        print('%-24s d=%d | %s' % (f[:-4], d, ' | '.join(cells)))


if __name__ == '__main__':
    main()
