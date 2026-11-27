# Last updated 2026-11-27 14:43 by the prior-art checker of X51
"""Print the stage-5 and stage-6 rows of X45's rational M40 rows (levels 3-5)."""
import pickle, sys
from pathlib import Path
import sympy as sp
root = Path(__file__).resolve().parents[2]
with (root / 'X45/scratch/rowsQ.pkl').open('rb') as fp:
    names, rows, om = pickle.load(fp)
X = sp.symbols(' '.join(names))
def expr(f):
    return sum(sp.Rational(int(c.p), int(c.q)) * sp.prod([x**k for x, k in zip(X, m) if k]) for m, c in f.items())
keys = [k for k in sorted(rows) if k[0] in tuple(int(a) for a in sys.argv[1:])]
for k in keys:
    e = sp.expand(expr(rows[k]))
    print(k, ':', sp.collect(e, [x for x in X if str(x).startswith('e')], evaluate=True) if len(e.args) < 40 else e)
    print()
