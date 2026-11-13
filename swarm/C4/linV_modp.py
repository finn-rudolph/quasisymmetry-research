"""Modular (mod p) rank version of linV_exact.py: same exact rational matrix, reduced mod two large primes.
d(K) = n_low(K) - #pivots in columns of degree <= K (columns ordered by decreasing degree).
Run: swarm/sw run C4 swarm/C4/linV_modp.py N kinds
"""
import sys, time
import numpy as np
from linV_exact import build


def rank_pivots_modp(rows, ncol, p):
    M = np.zeros((len(rows), ncol), dtype=np.int64)
    for i, r in enumerate(rows):
        for k, c in r.items():
            M[i, k] = (c.numerator % p) * pow(c.denominator % p, -1, p) % p
    pivots = []
    r = 0
    nr = M.shape[0]
    for cidx in range(ncol):
        if r >= nr:
            break
        nz = np.nonzero(M[r:, cidx])[0]
        if nz.size == 0:
            continue
        pr = r + nz[0]
        if pr != r:
            M[[r, pr]] = M[[pr, r]]
        inv = pow(int(M[r, cidx]), -1, p)
        M[r] = (M[r] * inv) % p
        rowsnz = np.nonzero(M[:, cidx])[0]
        rowsnz = rowsnz[rowsnz != r]
        if rowsnz.size:
            f = M[rowsnz, cidx][:, None]
            M[rowsnz] = (M[rowsnz] - f * M[r][None, :]) % p
        pivots.append(cidx)
        r += 1
    return pivots


if __name__ == "__main__":
    N = int(sys.argv[1])
    kinds = sys.argv[2].split(",") if len(sys.argv) > 2 else ["gen"]
    for kind in kinds:
        t0 = time.time()
        rows, ncol, coldeg = build(N, kind)
        rows = [r for r in rows if r]
        for p in (2147483647, 2147483629):
            piv = rank_pivots_modp(rows, ncol, p)
            ds = []
            for K in range(0, N - 1):
                nlow = sum(1 for d in coldeg if d <= K)
                plow = sum(1 for q in piv if coldeg[q] <= K)
                ds.append(nlow - plow)
            print(f"seed {kind} N={N} p={p}: equations {len(rows)} unknowns {ncol} rank {len(piv)}  d(K=0..{N-2}) = {ds}  ({time.time()-t0:.0f} s)", flush=True)
