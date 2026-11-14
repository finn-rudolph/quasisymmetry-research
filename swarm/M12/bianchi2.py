"""Bianchi relations at degree N-2 combined so that the (absent) second-order rows of degree N-1 drop out.
Counts how many such combinations exist and whether, together with the degree <= N-3 Bianchi rows, they span the
left kernel of the top-two-block matrix T2.  usage: bianchi2.py N U [mode]"""
import sys
import numpy as np
from m12lib import build, rank, kernel, jets_from, seed_background, random_background, P
from bianchi import build_Y

N = int(sys.argv[1]); U = tuple(sys.argv[2]); mode = sys.argv[3] if len(sys.argv) > 3 else 'seed'
rng = np.random.default_rng(31)
if mode == 'seed':
    jets = jets_from(seed_background(N, 'A'))
elif mode == 'sol':
    from soljets import background
    jets = jets_from(background(2, N, rng, form=('c' if 'c' in U else 'B'))[0])
else:
    jets = jets_from(random_background(N + 3, rng))
M, meta, rowmeta = build(jets, N, U)
dm = {m: N - 1 for m in range(6)}
Mx, _, rowx = build(jets, N, U, dmax=dm)          # rows incl. 2nd-order rows of degree N-1 (incomplete there)
deg = np.array([sum(m[1]) for m in meta])
Y1, _ = build_Y(jets, N, rowmeta, N - 3)
Y2, outs = build_Y(jets, N, rowx, N - 2)
top = [q for q, (j, mu) in enumerate(outs) if sum(mu) == N - 2]
Y2 = Y2[top]
absent = [r for r, (m, mo) in enumerate(rowx) if m < 5 and sum(mo) == N - 1]
present = [r for r, (m, mo) in enumerate(rowx) if not (m < 5 and sum(mo) == N - 1)]
assert [rowx[r] for r in present] == list(rowmeta)
Z = kernel(Y2[:, absent].T.copy())                 # combinations killing the absent rows
S = (Z @ Y2[:, present]) % P if Z.shape[0] else np.zeros((0, len(present)), dtype=np.int64)
cols = np.where(deg >= N - 1)[0]
T = M[:, cols]
rel = np.where(T.any(axis=1))[0]
print(f'{mode} U={"".join(U)} N={N}: degree-(N-2) Bianchi relations {len(top)}, combinations without absent rows {Z.shape[0]}')
print(f'  S.T2 zero: {not ((S @ T) % P).any()};  S.M zero: {not ((S @ M) % P).any()}')
L = len(rel) - rank(T[rel])
print(f'  leftker T2 on relevant rows {L}; rank Bianchi(<=N-3) {rank(Y1[:, rel])}; rank with new {rank(np.concatenate([Y1[:, rel], S[:, rel]]))}')
