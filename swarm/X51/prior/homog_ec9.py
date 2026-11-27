# Last updated 2026-11-27 14:43 by the prior-art checker of X51
"""Is EC9 weighted homogeneous? Test wt(level-n coordinate) = n - 2, wt(h) = wt(g) = wt(s) = 1, on the core
equations and on the elimination numerators/pivots."""
import pickle
from collections import Counter
from pathlib import Path
root = Path(__file__).resolve().parents[2]
with (root / 'M79/scratch/tmp/evencore_q.pkl').open('rb') as fp:
    d = pickle.load(fp)
names = d['names']
def wt(n):
    if n in ('ph', 'pg', 'ps'):
        return 1
    return int(n[1]) - 2
W = [wt(n) for n in names]
def wdeg(m):
    return sum(w * k for w, k in zip(W, m))
for j, f in enumerate(d['core']):
    c = Counter(wdeg(m) for m in f)
    print('core', j, 'weighted degrees', dict(sorted(c.items())))
bad = 0
for v, num, pv in d['elim']:
    (m, _), = pv.items()
    c = Counter(wdeg(e) for e in num)
    target = wt(v) + wdeg(m)
    if set(c) != {target}:
        bad += 1
        print('elim', v, 'not homogeneous', dict(c), 'target', target)
print('elim numerators homogeneous with deg = wt(var) + deg(pivot):', len(d['elim']) - bad, 'of', len(d['elim']))
