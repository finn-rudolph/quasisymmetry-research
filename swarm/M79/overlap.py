"""M79: pairwise overlaps of known sets of the fibre over h = 1 (npy files of X rows, or the prior's json).
usage: overlap.py SET [SET ...]   (SET: a .npy of rows X, a bfs.py run directory, or prior/mono_run1_known.json)"""
import sys, os, json
import numpy as np


def load(p):
    if os.path.isdir(p):
        return np.load(os.path.join(p, 'known.npy'))
    if p.endswith('.json'):
        d = json.load(open(p))
        return np.array(d['re']) + 1j * np.array(d['im'])
    return np.load(p)


def count(A, B):
    m = 0
    for x in B:
        d = np.max(np.abs(A - x[None, :]) / np.maximum(np.abs(x), 1.0)[None, :], axis=1)
        m += int(d.min() < 1e-6)
    return m


sets = [(p, load(p)) for p in sys.argv[1:]]
for p, S in sets:
    print('%s: %d points' % (p, len(S)))
for a in range(len(sets)):
    for b in range(a + 1, len(sets)):
        A, B = sets[a][1], sets[b][1]
        m = count(A, B)
        print('overlap %s & %s: %d (|A| %d, |B| %d; Lincoln-Petersen without the shared start: %s)' % (
            os.path.basename(sets[a][0].rstrip('/')), os.path.basename(sets[b][0].rstrip('/')), m, len(A), len(B),
            '%.0f' % ((len(A) - 1) * (len(B) - 1) / (m - 1)) if m > 1 else 'inf'))
