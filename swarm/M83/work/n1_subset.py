# Last updated 2026-11-23 19:58 by M83 (Claude Fable 5.2)
"""M83 check (n1): which small subsets of the stage-10 rows restricted to nr2 = 0 already give the unit ideal on the
line (t an unknown, guards inverted)? A unit ideal of a subset is a unit ideal of the whole (sound); the smallest
subset is the cheapest plane run. msolve -g 2 through qslib.msolve.
usage: n1_subset.py SYS.json P SCRATCH subset(,) [subset ...]   (indices of the rows in file order)"""
import sys, json, os
from qslib import msolve
S = json.load(open(sys.argv[1])); P = int(sys.argv[2]); scr = sys.argv[3]
names = S['vars']; i2 = names.index('nr2'); keep = ['a2v', 'a3v', 's1v', 'nr3']
rows, labels = [], []
for p_ in S['polys']:
    if p_['label'] == 'inv':
        G = {}
        for kk, e, c in p_['terms']:
            if e[5] == 1: G[int(kk)] = (G.get(int(kk), 0) + int(c)) % P
        continue
    d = {}
    for kk, e, c in p_['terms']:
        if e[i2] > 0: continue
        key = (0,) + tuple(e[names.index(n)] for n in keep) + (int(kk),)
        d[key] = (d.get(key, 0) + int(c)) % P
    rows.append({k: v for k, v in d.items() if v}); labels.append(p_['label'])
guard = {(1, 0, 0, 0, 0, k): c for k, c in G.items() if c}; guard[(0, 0, 0, 0, 0, 0)] = P - 1
for sub in sys.argv[4:]:
    idx = [int(x) for x in sub.split(',')]
    path = os.path.join(scr, 'n1_subset.ms')
    msolve.write_input(path, [rows[i] for i in idx] + [guard], P, ['zg'] + keep + ['t'])
    run = msolve.run_msolve(path, timeout=300, mode='g2', threads=2)
    a = run.answer
    print('rows %s (%s; terms %s): %s%s, %.1f s' % (sub, [labels[i] for i in idx], [len(rows[i]) for i in idx], a.status, '' if a.ok else ' (' + a.reason + ')', run.seconds), flush=True)
