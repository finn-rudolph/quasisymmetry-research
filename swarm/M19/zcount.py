"""M19: exact (mod p) points of Z_6 by linear algebra, and the stage counts AT SOLUTION POINTS.

Construction (normalised base B0 = e_z, g0 = e_x, random c0): level 2 random solution; level 3 solution whose kernel
coordinates make level 4 solvable ([Phi]_0 = 0, affine in level 3); then stage 6 given the 3-jet is affine in levels
4..6 (weights) and imposes no further condition on the 3-jet (ccount.py 3 4 6: 1 condition = [Phi]_0), so levels 4..6
are one linear solve (random point of the affine fibre).  Then dim Z_6 = dim pi_3(Z_6) + fibre, and the conditions of
stages 7..Nmax on the 6-jet are counted at this point (syzygy-free rows, exact by affinity).
mode 'inv': everything restricted to the stellarator-invariant subspace (inv_counts.py).
usage: zcount.py Nmax [seed] [mode: gen|inv]"""
import sys
import time
import numpy as np
from cart import Cart, base_point, rank, nullspace, solve_affine, P

Nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 11
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 0
mode = sys.argv[3] if len(sys.argv) > 3 else 'gen'
rng = np.random.default_rng(seed)
t0 = time.time()
S = Cart(Nmax)
R = S.R
par = lambda m: (m[1] + m[2]) % 2
if mode == 'inv':
    cok = np.array([(par(R.mons[c[3]]) == 0) if c[0] == 'p' else
                    (par(R.mons[c[3]]) == (1 if c[2] == 0 else 0)) if c[0] == 'B' else True for c in S.cols])
    rok = np.array([(par(R.mons[r[3]]) == (1 if r[2] == 0 else 0)) if r[0] == 'E1' else par(R.mons[r[3]]) == 1
                    for r in S.rows])
else:
    cok = np.ones(S.nunk, bool)
    rok = np.ones(S.neq, bool)
keep = rok.copy()
for i, r in enumerate(S.rows):
    if r[0] == 'E1' and r[2] == 2 and R.mons[r[3]][2] >= 1:
        keep[i] = False
X, B0, g0, c0 = base_point(S, rng, B0=[0, 0, 1], g0=[1, 0, 0])


def lin_block(X, rows, cols):
    Y = X.copy(); Y[cols] = 0
    base = S.residual(Y)
    M = np.zeros((len(rows), len(cols)), dtype=np.int64)
    for j, c in enumerate(cols):
        Z = Y.copy(); Z[c] = 1
        M[:, j] = (S.residual(Z)[rows] - base[rows]) % P
    return Y, base[rows], M


def solve_levels(X, levs, extra_rows=None, rng=rng):
    cols = np.nonzero(cok & np.isin(S.collev, levs))[0]
    rows = np.nonzero(keep & np.isin(S.rowlev, levs))[0]
    Y, b, M = lin_block(X, rows, cols)
    x, K = solve_affine(M, (-b) % P)
    if x is None:
        return None, None, None
    return Y, cols, (x, K, M)


# level 2
Y, cols, (x, K, M) = solve_levels(X, [2])
X = Y; X[cols] = (x + K @ rng.integers(0, P, K.shape[1])) % P
k2 = K.shape[1]
# level 3 with look-ahead on level 4 (the level-4 genuine condition is affine in the level-3 kernel coordinates)
Y, cols3, (x, K3, M) = solve_levels(X, [3])
X = Y; X[cols3] = x
cols4 = np.nonzero(cok & (S.collev == 4))[0]
rows4 = np.nonzero(keep & (S.rowlev == 4))[0]
_, b4, M4 = lin_block(X, rows4, cols4)
W = nullspace(M4.T % P).T
A = np.zeros((len(rows4), K3.shape[1]), dtype=np.int64)
for j in range(K3.shape[1]):
    Z = X.copy(); Z[cols3] = (Z[cols3] + K3[:, j]) % P
    _, bj, _ = lin_block(Z, rows4, cols4)
    A[:, j] = (bj - b4) % P
kap, Nk = solve_affine((W @ A) % P, (-(W @ b4)) % P)
assert kap is not None, "level-3 look-ahead failed"
kap = (kap + Nk @ rng.integers(0, P, Nk.shape[1])) % P
X[cols3] = (X[cols3] + K3 @ kap) % P
dim3 = 1 + k2 + Nk.shape[1]
# stage 6 given the 3-jet: levels 4..6 jointly
Y, cols, (x, K, M) = solve_levels(X, [4, 5, 6])
assert x is not None, "stage-6 solve given the 3-jet failed"
X = Y; X[cols] = (x + K @ rng.integers(0, P, K.shape[1])) % P
res = S.residual(X)
ok6 = not res[(S.rowlev <= 6) & rok].any()
dimZ6 = dim3 + K.shape[1]
print(f"mode {mode}, seed {seed}: exact Z_6 point (all rows of level <= 6 vanish: {ok6}); dim pi_3(Z_6) = {dim3} "
      f"(c0 + level-2 kernel {k2} + level-3 kernel {K3.shape[1]} - 1), fibre over the 3-jet {K.shape[1]} "
      f"=> dim Z_6 = {dimZ6}  ({time.time() - t0:.0f}s)", flush=True)
prev = None
for N in range(7, Nmax + 1):
    rH = np.nonzero(keep & (S.rowlev > 6) & (S.rowlev <= N))[0]
    iH = np.nonzero(cok & (S.collev > 6) & (S.collev <= N))[0]
    _, b, M = lin_block(X, rH, iH)
    rk = rank(M)
    cnd = M.shape[0] - rk
    print(f"stage {N}: conditions on the 6-jet at this solution point {cnd}"
          + (f" (new {cnd - prev})" if prev is not None else "")
          + f"; expected dim pi_6(Z_{N}) = {dimZ6 - cnd}  (M {M.shape}, rank {rk}, {time.time() - t0:.0f}s)", flush=True)
    prev = cnd
