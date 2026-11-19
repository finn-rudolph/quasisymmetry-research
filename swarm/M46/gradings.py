"""M46: weight vectors W on (h0,g0,s0,s1,s2,nr2,nr3,ni2) for which every one of the 19 polynomials is W-homogeneous
(= scaling symmetries of the full system); exact (fmpz_mat rank / nullspace of all exponent differences)."""
from flint import fmpz_mat
from m46lib import load_core
F = load_core()
diffs = set()
for q in F:
    exps = [tuple(a) + tuple(e) for e, cp in q.items() for a in cp]
    e0 = exps[0]
    for e in exps[1:]:
        diffs.add(tuple(x - y for x, y in zip(e, e0)))
diffs = sorted(diffs)
M = fmpz_mat(len(diffs), 8, [v for d in diffs for v in d])
print('distinct exponent differences:', len(diffs), 'rank:', M.rank())
X, nullity = M.nullspace()
print('nullity (number of independent scaling symmetries):', nullity)
print([[int(X[i, j]) for i in range(8)] for j in range(nullity)])
# and for the B-tops only
from m46lib import layers
diffs = set()
for q in F:
    top = layers(q)[1][0]
    exps = [tuple(a) + tuple(e) for e, cp in top.items() for a in cp]
    e0 = exps[0]
    for e in exps[1:]:
        diffs.add(tuple(x - y for x, y in zip(e, e0)))
diffs = sorted(diffs)
M = fmpz_mat(len(diffs), 8, [v for d in diffs for v in d])
X, nullity = M.nullspace()
print('B-tops: nullity', nullity, [[int(X[i, j]) for i in range(8)] for j in range(nullity)])
