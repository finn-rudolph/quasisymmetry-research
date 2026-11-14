"""Depth-3 elements (general form): leading (degree N-2) parts of ker of the top three blocks, at seed A.
Composition by unknown, t-dependence, and comparison with Theorem A's symbol kernel g_{N-2}.
usage: depth3.py N [sol]"""
import sys
import numpy as np
from m12lib import build, rank, kernel, rref, jets_from, seed_background, P

N = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'seed'
U = ('E', 'F', 'L', 'c')
if mode == 'sol':
    from soljets import background
    jets = jets_from(background(2, N, np.random.default_rng(5), form='c')[0])
else:
    jets = jets_from(seed_background(N, 'A'))
M, meta, rowmeta = build(jets, N, U)
deg = np.array([sum(m[1]) for m in meta]); comp = np.array([m[0] for m in meta]); tdeg = np.array([m[1][2] for m in meta])
top3 = np.where(deg >= N - 2)[0]; lev0 = np.where(deg == N - 2)[0]
K3 = kernel(M[:, top3])
pos = {c: i for i, c in enumerate(top3)}
lead = K3[:, [pos[c] for c in lev0]] % P
r = rank(lead)
print(f'{mode}: dim ker T3 {K3.shape[0]}, leading parts at degree N-2: {r}')
for cmp in U:
    sel = [i for i, c in enumerate(lev0) if comp[c] == cmp]
    print(f'  rank on {cmp}: {rank(lead[:, sel])}')
selLc = [i for i, c in enumerate(lev0) if comp[c] in ('L', 'c')]
Y = kernel(lead[:, selLc].T.copy())
print('  leading parts with L = c = 0:', rank((Y @ lead) % P) if Y.shape[0] else 0)
selt = [i for i, c in enumerate(lev0) if tdeg[c] > 0]
Y2 = kernel(lead[:, selt].T.copy())
print('  leading parts that are t-independent:', rank((Y2 @ lead) % P) if Y2.shape[0] else 0)
# Theorem A symbol kernel at degree N-2 (E,F only): rows of level 0 (2nd order deg N-4, Ray deg N-3)
r0 = [i for i, (m, mo) in enumerate(rowmeta) if (m < 5 and sum(mo) == N - 4) or (m == 5 and sum(mo) == N - 3)]
ef = [i for i, c in enumerate(lev0) if comp[c] in ('E', 'F')]
G = kernel(M[np.ix_(r0, lev0[ef])])
print('  dim g_{N-2} (E,F symbol kernel):', G.shape[0])
Gfull = np.zeros((G.shape[0], len(lev0)), dtype=np.int64); Gfull[:, ef] = G
print('  rank [lead; g_{N-2}] =', rank(np.concatenate([lead, Gfull])), ' (= rank lead iff g_{N-2} inside)')
