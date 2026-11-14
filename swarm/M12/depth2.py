"""Structure of the depth-2 'junk' (kernel elements of the top two degree blocks with non-zero degree-(N-1) part).
For a background (seed A or random), unknown set U:
  sigma_N  = top-1 block (degree-N columns), K1 = its kernel
  T2       = columns of degree N-1, N;  L2 = projection of ker T2 onto the degree-(N-1) columns (the leading parts)
  report dim K1, dim ker T2, dim L2, dim ker sigma_{N-1} (degree-(N-1) columns, rows of M_N), and how L2 splits:
  rank of L2 restricted to E/F/L/c columns, dim (L2 cap {L = c = 0}).
usage: depth2.py N [U=EFL] [nrand]
"""
import sys
import numpy as np
from m12lib import build, rank, kernel, seed_background, random_background, jets_from, P

N = int(sys.argv[1]); U = tuple(sys.argv[2]) if len(sys.argv) > 2 else ('E', 'F', 'L')
nrand = int(sys.argv[3]) if len(sys.argv) > 3 else 1


def analyse(label, jets):
    M, meta, rowmeta = build(jets, N, U)
    deg = np.array([sum(m[1]) for m in meta]); comp = np.array([m[0] for m in meta])
    top1 = np.where(deg == N)[0]; top2 = np.where(deg >= N - 1)[0]; lev1 = np.where(deg == N - 1)[0]
    K1 = M.shape[1] and (len(top1) - rank(M[:, top1]))
    KT2 = kernel(M[:, top2])
    pos = {c: i for i, c in enumerate(top2)}
    lead = KT2[:, [pos[c] for c in lev1]]
    dL2 = rank(lead)
    dsig = len(lev1) - rank(M[:, lev1])
    parts = {}
    for cmp in U:
        sel = [i for i, c in enumerate(lev1) if comp[c] == cmp]
        parts[cmp] = rank(lead[:, sel]) if sel else 0
    # L2 cap {L = c = 0}: leading parts with no L/c component
    selLc = [i for i, c in enumerate(lev1) if comp[c] in ('L', 'c')]
    if selLc:
        # kernel of the map (combination of leading parts) -> L/c components, then rank of the leading parts there
        A = lead[:, selLc].T.copy()          # (n_Lc, dim) ; combos y with A y = 0
        Y = kernel(A)                         # rows: combinations
        efonly = rank((Y @ lead) % P) if Y.shape[0] else 0
    else:
        efonly = dL2
    print(f'{label:22s} U={"".join(U)} N={N}: dim ker sigma_N {K1}, ker sigma_(N-1) {dsig}, ker T2 {KT2.shape[0]}, '
          f'leading parts L2 {dL2} (rank on comps {parts}; with L=c=0: {efonly})', flush=True)


analyse('seed A', jets_from(seed_background(N, 'A')))
analyse('seed C', jets_from(seed_background(N, 'C')))
rng = np.random.default_rng(5)
for k in range(nrand):
    analyse(f'random #{k}', jets_from(random_background(N + 3, rng)))
