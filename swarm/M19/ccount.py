"""M19: exact (mod p) counts of the stage-N conditions on the K0-jet for the Cartesian one-system (analogue of
swarm/M15/pcount.py for the chart).  At a random F_p K0-jet (levels <= K0 random, level-1 data with B0.g0 = 0; optionally
the K0-jet is first made a point of Z_{K0} or Z_2), M = d(level > K0 rows)/d(level > K0 cols) is exact by the affine
property (N <= 2 K0 - 1 ... see cart.py: stage N affine in levels > (N+1)/2).  The syzygy rows (E1_z at monomials with
z-exponent >= 1, C(L-1,2) per level L, determined by div E1 = ... on lower levels) are dropped.
Prints conditions = rows - rank, and per level the top block rank/kernel/cokernel (syzygy-free).
usage: ccount.py K0 N1 N2 [seed] [jet: rand|z2]"""
import sys
import time
from math import comb
import numpy as np
from cart import Cart, base_point, rank, solve_affine, P

K0, N1, N2 = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
seed = int(sys.argv[4]) if len(sys.argv) > 4 else 0
jet = sys.argv[5] if len(sys.argv) > 5 else 'rand'
rng = np.random.default_rng(seed)
for N in range(N1, N2 + 1):
    t0 = time.time()
    assert 2 * K0 >= N, "need affine regime: 2 K0 >= N"
    S = Cart(N)
    X, B0, g0, c0 = base_point(S, rng)
    lo = (S.collev >= 2) & (S.collev <= K0)
    X[lo] = rng.integers(0, P, lo.sum())
    if jet == 'z2':     # make levels 1-2 a solution (the top blocks depend on level 1 only anyway)
        lc = S.level_cols(2)
        Nn = S.residual(X)[S.level_rows(2)]
        x, K = solve_affine(S.block(X, 2, 2), (-Nn) % P)
        X[lc] = (x + K @ rng.integers(0, P, K.shape[1])) % P
    keep = np.ones(S.neq, bool)
    for i, r in enumerate(S.rows):
        if r[0] == 'E1' and r[2] == 2 and S.R.mons[r[3]][2] >= 1:
            keep[i] = False
    rH = np.nonzero(keep & (S.rowlev > K0))[0]
    iH = np.nonzero(S.collev > K0)[0]
    F0 = S.residual(X)[rH]
    M = np.zeros((len(rH), len(iH)), dtype=np.int64)
    for j, c in enumerate(iH):
        Y = X.copy()
        Y[c] = (Y[c] + 1) % P
        M[:, j] = (S.residual(Y)[rH] - F0) % P
    rk = rank(M)
    tb = []
    for l in range(K0 + 1, N + 1):
        rows = np.nonzero(S.rowlev[rH] == l)[0]
        cols = np.nonzero(S.collev[iH] == l)[0]
        rt = rank(M[np.ix_(rows, cols)])
        tb.append(f"l={l}: {len(rows)}x{len(cols)} ker {len(cols) - rt} coker {len(rows) - rt}")
    print(f"K0={K0} N={N}: M {M.shape}, rank {rk}, conditions {M.shape[0] - rk}; " + "; ".join(tb) +
          f"  ({time.time() - t0:.0f}s)", flush=True)
