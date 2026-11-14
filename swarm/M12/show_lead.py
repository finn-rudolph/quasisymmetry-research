"""Print the leading (degree N-1) parts of the depth-2 kernel elements (top two blocks), in reduced echelon form,
as monomial supports, at seed A.  usage: show_lead.py N U
"""
import sys
import numpy as np
from m12lib import build, rank, kernel, rref, seed_background, jets_from, P

N = int(sys.argv[1]); U = tuple(sys.argv[2])
import os
if os.environ.get("RND"):
    from m12lib import random_background
    jets = jets_from(random_background(N + 3, np.random.default_rng(int(os.environ["RND"]))))
else:
    jets = jets_from(seed_background(N, "A"))
M, meta, _ = build(jets, N, U)
deg = np.array([sum(m[1]) for m in meta])
top2 = np.where(deg >= N - 1)[0]; lev1 = np.where(deg == N - 1)[0]
KT2 = kernel(M[:, top2])
pos = {c: i for i, c in enumerate(top2)}
lead = KT2[:, [pos[c] for c in lev1]] % P
r, piv, R = rref(lead)
print('dim leading parts', r)
for i in range(r):
    row = R[i]
    terms = [(meta[lev1[j]], int(row[j]) if row[j] < P // 2 else int(row[j]) - P) for j in np.nonzero(row)[0]]
    by = {}
    for (cmp, mono), v in terms:
        by.setdefault(cmp, []).append(mono)
    print(f' vec {i}: ' + '; '.join(f'{c}: {len(ms)} monos, s-degrees {sorted(set(m[1] for m in ms))}, '
                                    f't-degrees {sorted(set(m[2] for m in ms))}' for c, ms in by.items()))
    if 'L' in by:
        print('    L monomials (psi,s):', [(m[0], m[1]) for m in by['L']])
print('env RND =', os.environ.get('RND'), ' checksum of reduced leading parts:', int(R[:r].sum() % P), ' E0 =', int(jets['E'].a[0, 0, 0]))
