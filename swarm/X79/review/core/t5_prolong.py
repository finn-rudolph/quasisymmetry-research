"""T5: two_step.md Proposition: dimension of degree-m homogeneous initial terms (all lower terms zero) that extend
through degree m+1 (expect 5 for m>=2) and through degree m+2 (expect 0 for m>=4 when (1) holds; type/bound.md uses
<=3,5,4,2 for m=0..3). Random fields, a non-round axis, and a round axis (where (1) fails: expect 2 for m>=4)."""
import sys, json, random
from fractions import Fraction as Fr
import numpy as np
sys.path.insert(0, 'swarm/X79/review/core')
from vjet import Ring, strain_matrix, rank
from t2_formula1 import B_solovev, B_axis


def ext_dim(B, R, m, k):
    """dim of degree-m initial terms extending through degree m+k (equations through degree m+k-1)"""
    n = m + k
    M, nr, nc = strain_matrix(B, R, n)
    cols = [i * nc + a for i in range(3) for a in range(nc) if m <= R.deg[a] <= n]
    colsh = [i * nc + a for i in range(3) for a in range(nc) if m < R.deg[a] <= n]
    A = M[:, cols]; Ah = M[:, colsh]
    sol = len(cols) - rank(A, R.p); solh = len(colsh) - rank(Ah, R.p)
    return sol - solh


p = 40009
cases = []
for seed in (1, 2):
    rng = random.Random(seed); R = Ring(10, p)
    B = []
    for i in range(3):
        b = R.zero()
        for kk in range(R.n):
            if R.deg[kk] <= 3:
                b[kk] = rng.randrange(p)
        B.append(b)
    cases.append((f'random {seed}', B, R))
R = Ring(10, p)
cases.append(('solovev c=2 axis (non-round)', B_solovev(R, 1, 2, 1, 1, '1', '0'), R))
cases.append(('solovev c=4 axis (round)', B_solovev(R, 1, 4, 1, 1, '1', '0'), R))
for name, B, R in cases:
    row = dict(case=name)
    for m in range(0, 8):
        row[f'm{m}'] = [ext_dim(B, R, m, 0) if m >= 1 else 3, ext_dim(B, R, m, 1), ext_dim(B, R, m, 2)]
    print(json.dumps(row), flush=True)
