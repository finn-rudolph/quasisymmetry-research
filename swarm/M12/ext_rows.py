"""Which rows obstruct the extension of ker sigma_{N-1} elements? Solve sigma_N x2 = -tau x using only the 2nd-order
rows of level 2, only the Raychaudhuri rows of level 2, or both; for x in X_{N-1} (t-indep) and in the full kernel.
usage: ext_rows.py N U [mode]"""
import sys
import numpy as np
from m12lib import build, rank, kernel, jets_from, random_background, seed_background, P

N = int(sys.argv[1]); U = tuple(sys.argv[2]); mode = sys.argv[3] if len(sys.argv) > 3 else 'rand'
rng = np.random.default_rng(8)
jets = jets_from(seed_background(N, 'A')) if mode == 'seed' else jets_from(random_background(N + 3, rng))
M, meta, rowmeta = build(jets, N, U)
deg = np.array([sum(m[1]) for m in meta]); tdeg = np.array([m[1][2] for m in meta])
lev1 = np.where(deg == N - 1)[0]; top = np.where(deg == N)[0]
r1 = [i for i, (m, mo) in enumerate(rowmeta) if (m < 5 and sum(mo) == N - 3) or (m == 5 and sum(mo) == N - 2)]
r2s = [i for i, (m, mo) in enumerate(rowmeta) if m < 5 and sum(mo) == N - 2]
r2r = [i for i, (m, mo) in enumerate(rowmeta) if m == 5 and sum(mo) == N - 1]
Kf = kernel(M[np.ix_(r1, lev1)])
ti = np.array([tdeg[c] == 0 for c in lev1])
print(f'{mode} U={"".join(U)} N={N}: dim ker sigma_(N-1) = {Kf.shape[0]}')


def obrank(rows):
    A = M[np.ix_(rows, top)]
    R = (-(M[np.ix_(rows, lev1)] @ Kf.T)) % P     # columns: tau x for basis x
    # rank of the obstruction = rank([A | R]) - rank(A)
    return rank(np.concatenate([A, R], axis=1)) - rank(A)


for lab, rows in (('2nd-order rows', r2s), ('Ray rows', r2r), ('both', r2s + r2r)):
    print(f'  obstruction rank on full ker sigma_(N-1) using {lab}: {obrank(rows)}')
# t-structure: minimal t-degree of x2 for x in X_{N-1} (t-independent), for 2nd-order rows only / jointly
Xt = kernel(M[np.ix_(r1, lev1[ti])])
for lab, rows in (('2nd-order rows', r2s), ('both', r2s + r2r)):
    ks = []
    for a in range(Xt.shape[0]):
        x = np.zeros(len(lev1), dtype=np.int64); x[ti] = Xt[a]
        rhs = (-(M[np.ix_(rows, lev1)] @ x)) % P
        for k in range(N + 1):
            cols = [c for c in top if tdeg[c] <= k]
            A = M[np.ix_(rows, cols)]
            if rank(np.concatenate([A, rhs[:, None]], axis=1)) == rank(A):
                ks.append(k); break
    print(f'  X_(N-1) (dim {Xt.shape[0]}): minimal t-degree of x2 using {lab}: {ks}')
