# Last updated 2026-11-27 14:43 by the prior-art checker of X51
"""Structure of X45's rational M40 rows (rowsQ.pkl): per row, the levels present, the degree in each level and the
pivot structure of the top level."""
import pickle
from pathlib import Path
root = Path(__file__).resolve().parents[2]
with (root / 'X45/scratch/rowsQ.pkl').open('rb') as fp:
    names, rows, om = pickle.load(fp)
print('names', names)
lev = {n: (int(n[1]) if n.startswith('e') else 0) for n in names}
def info(f):
    levels = {}
    for m in f:
        for n, k in zip(names, m):
            if k and lev[n]:
                levels[lev[n]] = max(levels.get(lev[n], 0), k)
    # total degree in each level
    tdeg = {}
    for m in f:
        dl = {}
        for n, k in zip(names, m):
            if k and lev[n]:
                dl[lev[n]] = dl.get(lev[n], 0) + k
        for L, k in dl.items():
            tdeg[L] = max(tdeg.get(L, 0), k)
    return dict(sorted(tdeg.items()))
for key in sorted(rows, key=lambda k: (k[0], k[1])):
    f = rows[key]
    print(key, 'terms', len(f), 'max total degree per level', info(f))
