"""Referee of M79: for the re-tracked edges (ref_track.py edges), the detours M79's task actually took, from the
final edges.jsonl of seed 13 (copied after ORBIT ended: swarm/M79/scratch/cl/final/bfs_s13/) and the local runs'
edges.jsonl; the other cluster seeds' edges were not copied.  usage: ref_edges_det.py EDGES.jsonl
"""
import sys, os, json
S = 'swarm/M79/scratch'
lines = [json.loads(l) for l in open(sys.argv[1])]
src = {'cl/bfs_s13': os.path.join(S, 'cl/final/bfs_s13/edges.jsonl')}
for r in ('bfs_t1', 'bfsB', 'bfsC', 'bfsD', 'bfsE'):
    src[r] = os.path.join(S, r, 'edges.jsonl')
need = {}
for o in lines:
    need.setdefault(o['run'], set()).add((o['parent'], o['loop']))
det = {}
for run, f in src.items():
    if run not in need:
        continue
    for line in open(f):
        r = json.loads(line)
        key = (r['i'], r['l'])
        if key in need[run] and r.get('cls') in ('new', 'known'):
            det[(run,) + key] = (r.get('det', 0), r.get('j'))
from collections import Counter
tab = Counter()
for o in lines:
    d = det.get((o['run'], o['parent'], o['loop']))
    tag = 'unrecorded' if d is None else ('M79 detoured' if d[0] else 'M79 straight')
    if d is not None and d[1] != o['child']:
        tag += ' (recorded child %s differs!)' % d[1]
    tab[(o['cls'], tag)] += 1
    print('%-11s %6d -l%-2d-> %6d  mine: %-5s  %s' % (o['run'], o['parent'], o['loop'], o['child'], o['cls'], tag))
print('summary (my class, what M79 did):')
for k, v in sorted(tab.items()):
    print('  %-6s %-30s %d' % (k[0], k[1], v))
