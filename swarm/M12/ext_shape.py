"""For x in X_{N-1} (t-independent part of the symbol kernel at degree N-1), find the extension x2 (degree N) with
sigma_N x2 = -tau x, restricting x2 to columns of t-degree <= k; report the minimal k, and the t-degree profile of tau x.
Also: depth-3 leading parts (top-3 kernel at solution jets) by unknown and t-degree.
usage: ext_shape.py N U [sol]
"""
import sys, os
import numpy as np
from m12lib import build, rank, kernel, rref, jets_from, random_background, seed_background, P

N = int(sys.argv[1]); U = tuple(sys.argv[2]); mode = sys.argv[3] if len(sys.argv) > 3 else 'rand'
rng = np.random.default_rng(8)
if mode == 'sol':
    from soljets import background
    jets = jets_from(background(2, N, rng, form=('c' if 'c' in U else 'B'))[0])
elif mode == 'seed':
    jets = jets_from(seed_background(N, 'A'))
else:
    jets = jets_from(random_background(N + 3, rng))
M, meta, rowmeta = build(jets, N, U)
deg = np.array([sum(m[1]) for m in meta]); tdeg = np.array([m[1][2] for m in meta])
lev1 = np.where(deg == N - 1)[0]; top = np.where(deg == N)[0]
rows_lev1 = [i for i, (m, mo) in enumerate(rowmeta) if (m < 5 and sum(mo) == N - 3) or (m == 5 and sum(mo) == N - 2)]
rows_lev2 = [i for i, (m, mo) in enumerate(rowmeta) if (m < 5 and sum(mo) == N - 2) or (m == 5 and sum(mo) == N - 1)]
# X_{N-1}: kernel of level-1 rows on t-independent degree-(N-1) columns
ti = [c for c in lev1 if tdeg[c] == 0]
Ksym = kernel(M[np.ix_(rows_lev1, ti)])
print(f'{mode}: U={"".join(U)} N={N}: dim X_(N-1) (t-indep symbol kernel) = {Ksym.shape[0]}; full symbol kernel at N-1 = '
      f'{len(lev1) - rank(M[np.ix_(rows_lev1, lev1)])}')
for a in range(Ksym.shape[0]):
    x = np.zeros(M.shape[1], dtype=np.int64); x[ti] = Ksym[a]
    rhs = (-M[rows_lev2] @ x) % P
    prof = sorted({rowmeta[rows_lev2[i]][1][2] for i in np.nonzero(rhs)[0]})
    found = None
    for k in range(N + 1):
        cols = [c for c in top if tdeg[c] <= k]
        A = M[np.ix_(rows_lev2, cols)]
        if rank(np.concatenate([A, rhs[:, None]], axis=1)) == rank(A):
            found = k; break
    print(f'  x{a}: tau x has t-degrees {prof}; extension needs x2 with t-degree <= {found}')
