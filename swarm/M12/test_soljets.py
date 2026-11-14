"""Top-block kernels of the extended operator at NON-SYMMETRIC solution jets (soljets.py) vs seed A and random jets.
usage: test_soljets.py N levels form(c|B) [ntrials]
"""
import sys, time
import numpy as np
from m12lib import build, rank, jets_from, seed_background, random_background
from soljets import background

N = int(sys.argv[1]); levels = int(sys.argv[2]); form = sys.argv[3]; ntr = int(sys.argv[4]) if len(sys.argv) > 4 else 1
U = ('E', 'F', 'L', 'c') if form == 'c' else ('E', 'F', 'L')


def tops(jets, label):
    M, meta, _ = build(jets, N, U)
    deg = np.array([sum(m[1]) for m in meta])
    t = [int((deg > N - k).sum()) - rank(M[:, deg > N - k]) for k in (1, 2, 3, 4)]
    print(f'{label:34s} U={"".join(U)} N={N}: ker top1..4 {t}', flush=True)


tops(jets_from(seed_background(N, 'A')), 'seed A')
rng = np.random.default_rng(21)
for k in range(ntr):
    t0 = time.time()
    funcs, cf = background(levels, N, rng, form=form, sdep=True)
    tops(jets_from(funcs), f'solution jet #{k} (levels<={levels}, s-dep)')
    print(f'   ({time.time() - t0:.0f}s)')
