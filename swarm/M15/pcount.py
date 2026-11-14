"""Exact (mod p) counts of the stage-N conditions on the K0-jet at a random F_p K0-jet (s-gauge sfix, fixed slice):
M = d(level > K0 rows)/d(level > K0 unknowns) is exact by the affine property (N <= 2 K0): column j = F_H(yL, e_j) - F_H(yL, 0).
Prints rows, rank, conditions = rows - rank (identity-free), and the top-block data per level (rank of the level-l block
on level-l unknowns, its kernel and cokernel).  usage: pcount.py p K0 N1 N2 [seed]"""
import sys, time, numpy as np
from chartp import ChartExact, FieldP


def rank_mod_p(M, p):
    M = M.copy() % p
    r, (m, n) = 0, M.shape
    for c in range(n):
        if r == m:
            break
        piv = np.nonzero(M[r:, c])[0]
        if len(piv) == 0:
            continue
        i = r + piv[0]
        if i != r:
            M[[r, i]] = M[[i, r]]
        inv = pow(int(M[r, c]), -1, p)
        M[r] = (M[r] * inv) % p
        nz = np.nonzero(M[:, c])[0]
        nz = nz[nz != r]
        if len(nz):
            M[nz] = (M[nz] - np.outer(M[nz, c], M[r]) % p) % p
        r += 1
    return r


p, K0, N1, N2 = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
seed = int(sys.argv[5]) if len(sys.argv) > 5 else 0
K = FieldP(p)
for N in range(N1, N2 + 1):
    t0 = time.time()
    CE = ChartExact(N, K)
    S = CE.S
    rng = np.random.default_rng(seed)
    yL = rng.integers(0, p, size=S.ny)
    yL[S.degy > K0] = 0
    iH = np.where(S.degy > K0)[0]
    rH = np.where(CE.lv > K0)[0]
    F0 = CE.residual(yL)[rH]
    M = np.zeros((len(rH), len(iH)), dtype=np.int64)
    for j, c in enumerate(iH):
        y = yL.copy(); y[c] = 1
        M[:, j] = (CE.residual(y)[rH] - F0) % p
    rk = rank_mod_p(M, p)
    # top blocks per level
    tb = []
    for l in range(K0 + 1, N + 1):
        rows = np.where(CE.lv[rH] == l)[0]
        cols = np.where(S.degy[iH] == l)[0]
        T = M[np.ix_(rows, cols)]
        rt = rank_mod_p(T, p)
        tb.append(f"l={l}: {len(rows)}x{len(cols)} rank {rt} ker {len(cols)-rt} coker {len(rows)-rt}")
    print(f"p={p} K0={K0} N={N}: M {M.shape}, rank {rk}, conditions {M.shape[0]-rk}; top blocks: " + "; ".join(tb) +
          f"  ({time.time()-t0:.0f}s)", flush=True)
