"""M104: one table from cal104.py's results.jsonl files (standard library only).
Last updated 2026-11-26 15:27 by lane M104 (Claude Opus 5.5)

usage: python3 swarm/M104/calsum.py DIR_OR_JSONL [...]     (a directory: its results.jsonl)
Columns: tag, line, scale k, guard weight g (inf = guard rows dropped), answer, wall s, CPU s, peak GB, closing degree,
zero reductions, F4 rounds, the run's time limit.
"""
import json, os, sys

for a in sys.argv[1:]:
    fn = os.path.join(a, 'results.jsonl') if os.path.isdir(a) else a
    if not os.path.exists(fn):
        print('%s: none yet' % fn)
        continue
    for line in open(fn):
        d = json.loads(line)
        st = 'UNIT' if d['unit'] else ('nonunit' if d['finished'] else 'unfinished')
        print('%-7s %-3s k=%-2d g=%-3s %-10s wall %7.1f cpu %7s %5.2f GB deg %-4s zero %-7s rounds %-6s limit %s'
              % (d['tag'], d['line'], d['k'], d['g'] or 'inf', st, d['wall'],
                 '%.0f' % d['cpu'] if d['cpu'] is not None else '-', d['gb'], d['deg'], d['zero'], d['rounds'],
                 int(d['timeout'])))
