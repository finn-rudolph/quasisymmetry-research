"""Referee of M79: injectivity of each loop's permutation in seed 13's final run (cluster, edges.jsonl copied after
ORBIT ended).  For every loop l (a task that took a detour ran another loop and is kept apart, keyed by (l, i)), the
recorded map i -> j over all successful tasks must be injective: two starts sent to one end would mean a path jump.
Also: the share of tasks with detours.  usage: ref_collisions.py RUNDIR
"""
import sys, os, json
from collections import Counter
rd = sys.argv[1]
inv = {}
coll = []
n = Counter()
for line in open(os.path.join(rd, 'edges.jsonl')):
    r = json.loads(line)
    n[r['cls']] += 1
    if r['cls'] == 'fail':
        continue
    if r.get('det', 0):
        n['detoured'] += 1
        continue
    key = (r['l'], r['j'])
    if key in inv and inv[key] != r['i']:
        coll.append((r['l'], inv[key], r['i'], r['j']))
    inv[key] = r['i']
print('%s: tasks %s' % (rd, dict(n)))
print('straight (undetoured) successful tasks checked: %d; collisions (two starts, one end, same loop): %d' % (
    len(inv), len(coll)))
for c in coll[:10]:
    print('  loop %d: %d and %d -> %d' % c)
