"""Exact (mod p) certificate data for Theorem C (theorem.md), at the prime of env M12_PRIME/P1_PRIME.
For seeds A, C, D: projection dims of ker M_N on K-jets and top-block kernels, Boozer form (N = 7) and general form
(N = 9); then top-block kernels at exact non-symmetric solution jets (soljets.py).
usage: certify.py [nsol]
"""
import sys, time
import numpy as np
from m12lib import build, rank, jets_from, seed_background, P
from soljets import background

nsol = int(sys.argv[1]) if len(sys.argv) > 1 else 2
print('prime', P, flush=True)


def report(label, jets, N, U):
    t0 = time.time()
    M, meta, _ = build(jets, N, U)
    deg = np.array([sum(m[1]) for m in meta]); nc = M.shape[1]; r = rank(M)
    pr = [(nc - r) - (int((deg > K).sum()) - rank(M[:, deg > K])) for K in range(N + 1)]
    tops = [int((deg > N - k).sum()) - rank(M[:, deg > N - k]) for k in (1, 2, 3, 4)]
    print(f'{label:22s} U={"".join(U):5s} N={N}: rank {r}/{nc}; proj {pr}; ker top1..4 {tops} ({time.time() - t0:.0f}s)',
          flush=True)


for nm in 'ACD':
    report(f'seed {nm}', jets_from(seed_background(7, nm)), 7, ('E', 'F', 'L'))
    report(f'seed {nm}', jets_from(seed_background(9, nm)), 9, ('E', 'F', 'L', 'c'))
rng = np.random.default_rng(int(P) % 1000)
for k in range(nsol):
    report(f'solution jet B #{k}', jets_from(background(2, 7, rng, form='B')[0]), 7, ('E', 'F', 'L'))
    report(f'solution jet c #{k}', jets_from(background(2, 9, rng, form='c')[0]), 9, ('E', 'F', 'L', 'c'))
