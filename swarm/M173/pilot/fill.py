"""M173: count the work of eliminating the C3 minors mod p, dense against sparse (Markowitz pivoting).

Dense: sum over steps of (rows left - 1) * (columns left - 1) entry updates (about n^3/3).
Sparse: right-looking elimination mod p on dict rows; at each step the pivot minimizes (r_i - 1)(c_j - 1) over the
nonzero entries of the sparsest few columns (Markowitz); the work is the number of entry updates
sum over eliminated rows of |pivot row| - 1, and the fill is the final number of nonzeros of L + U.
Run: swarm/sw run M173 swarm/M173/pilot/fill.py scratch/M173/minors/minor161_135.json [...]
"""
import json
import sys
import time

P = 65521


def sparse_elim(M):
    n = len(M)
    rows = [{j: x % P for j, x in enumerate(r) if x % P} for r in M]
    cols = {}
    for i, r in enumerate(rows):
        for j in r:
            cols.setdefault(j, set()).add(i)
    alive_r = set(range(n))
    work = 0
    lu = 0
    pivots = []
    for step in range(n):
        # Markowitz over the 8 sparsest columns
        cand = sorted(cols, key=lambda j: len(cols[j]))[:8]
        best = None
        for j in cand:
            for i in cols[j]:
                cost = (len(rows[i]) - 1) * (len(cols[j]) - 1)
                if best is None or cost < best[0]:
                    best = (cost, i, j)
        if best is None:
            return None, work, lu, pivots
        _, pi, pj = best
        prow = rows[pi]
        a = prow[pj]
        ainv = pow(a, P - 2, P)
        lu += len(prow) + len(cols[pj]) - 1
        pivots.append((pi, pj))
        for i in list(cols[pj]):
            if i == pi:
                continue
            r = rows[i]
            f = r[pj] * ainv % P
            for j, y in prow.items():
                v = (r.get(j, 0) - f * y) % P
                work += 1
                if v:
                    if j not in r:
                        cols[j].add(i)
                    r[j] = v
                else:
                    if j in r:
                        del r[j]
                        cols[j].discard(i)
        # remove pivot row and column
        for j in prow:
            cols[j].discard(pi)
        del cols[pj]
        for j in list(cols):
            if not cols[j]:
                pass
        alive_r.discard(pi)
        rows[pi] = {}
    return True, work, lu, pivots


for f in sys.argv[1:]:
    d = json.loads(open(f).read())
    M = d["matrix"]
    n = len(M)
    nz = sum(1 for r in M for x in r if x)
    dense = sum((n - k - 1) ** 2 for k in range(n))
    t0 = time.time()
    ok, work, lu, piv = sparse_elim(M)
    print(f"{f.split('/')[-1]}: n {n}, nonzeros {nz}, dense updates {dense:.3e}, sparse Markowitz updates {work:.3e} "
          f"(ratio {dense / max(work, 1):.1f}), nnz(L+U) {lu}, nonsingular mod p {ok}, {time.time() - t0:.1f} s",
          flush=True)
