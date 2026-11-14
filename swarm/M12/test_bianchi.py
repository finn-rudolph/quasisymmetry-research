"""Check the Bianchi syzygies: Y.M = 0 at seed A (all columns), Y.T2 = 0 at random jets; count how much of the left
kernel of the top-two-block matrix T2 they explain.  usage: test_bianchi.py N U [mode]"""
import sys, time
import numpy as np
from m12lib import build, rank, jets_from, seed_background, random_background, P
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
t0 = time.time()
M, meta, rowmeta = build(jets, N, U)
deg = np.array([sum(m[1]) for m in meta])
Y, outs = build_Y(jets, N, rowmeta, N - 3)
print(f'{mode} U={"".join(U)} N={N}: M {M.shape}, Y {Y.shape} ({time.time() - t0:.0f}s)')
for top in (2, 3):
    cols = np.where(deg >= N - top + 1)[0]
    T = M[:, cols]
    YT = (Y @ T) % P
    rel = np.where(T.any(axis=1))[0]
    print(f'  top-{top}: Y.T zero: {not YT.any()}; relevant rows {len(rel)}, rank T {rank(T)}, '
          f'leftker on relevant rows {len(rel) - rank(T)}, rank of Bianchi rows there {rank(Y[:, rel])}')
YM = (Y @ M) % P
print('  Y.M (all columns) zero:', not YM.any(), '; nonzero entries in columns of degree', sorted(set(deg[np.where(YM.any(axis=0))[0]])))
