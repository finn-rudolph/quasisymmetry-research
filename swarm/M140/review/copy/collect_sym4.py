"""Collect distinct real Z_4^sigma points from all runs (zsym_seed*.json J = 4, z4_ls.json converged symmetric
points) into runs/sym4_all.json in zsym's format (y = z[SYMIDX])."""
import json, glob
import numpy as np
import sys
import zsym
OUT = sys.argv[1] if len(sys.argv) > 1 else 'swarm/M140/lane/runs/sym4_all.json'

pts = []
for f in sorted(glob.glob('swarm/M140/lane/runs/zsym_seed*.json')):
    if f.endswith('_mp.json'):
        continue
    pts += [np.array(r['y']) for r in json.load(open(f)) if r['J'] == 4]
d = json.load(open('swarm/M140/lane/runs/z4_ls.json'))
for z, ok in zip(d['z'], d['ok']):
    z = np.array(z)
    if ok and np.abs(z[[1, 2, 5, 6, 10, 12]]).max() < 1e-10:
        pts.append(z[zsym.SYMIDX])
for f in sorted(glob.glob('swarm/M140/lane/runs/zjp_seed*.json')):
    for r in json.load(open(f)):
        z = np.array(r['z'])
        if r['J'] == 4 and np.abs(z[[1, 2, 5, 6, 10, 12]]).max() < 1e-10:
            pts.append(z[zsym.SYMIDX])
uniq = []
for y in pts:
    if all(np.abs(y - u).max() > 1e-6 for u in uniq):
        uniq.append(y)
print(len(pts), 'symmetric Z_4 points,', len(uniq), 'distinct')
json.dump([dict(J=4, y=u.tolist()) for u in uniq], open(OUT, 'w'))
