"""Projection dims of the extended kernel for alternative (consistent) truncations, at seeds and random jets.
Truncations: 'P1'  : 2nd-order rows to N-2, Raychaudhuri to N-1 (P1);
             'R-1' : Raychaudhuri only to N-2;
             'R-2' : Raychaudhuri only to N-3.
usage: trunc_scan.py N U(EFL|EFLc) [nrand]
"""
import sys
import numpy as np
from m12lib import build, rank, seed_background, random_background, jets_from

N = int(sys.argv[1]); U = tuple(sys.argv[2]); nrand = int(sys.argv[3]) if len(sys.argv) > 3 else 1
TR = {'P1': {m: N - 2 for m in range(5)} | {5: N - 1},
      'R-1': {m: N - 2 for m in range(5)} | {5: N - 2},
      'R-2': {m: N - 2 for m in range(5)} | {5: N - 3}}


def proj(jets, dmax):
    M, meta, _ = build(jets, N, U, dmax=dmax)
    deg = np.array([sum(m[1]) for m in meta]); nc = M.shape[1]
    r = rank(M)
    pr = [(nc - r) - (int((deg > K).sum()) - rank(M[:, deg > K])) for K in range(N + 1)]
    tops = [int((deg > N - k).sum()) - rank(M[:, deg > N - k]) for k in (1, 2, 3)]
    return pr, tops


bgs = [('seed A', jets_from(seed_background(N, 'A')))]
rng = np.random.default_rng(3)
for k in range(nrand):
    bgs.append((f'random #{k}', jets_from(random_background(N + 3, rng))))
for tn, dm in TR.items():
    for lab, jets in bgs:
        pr, tops = proj(jets, dm)
        print(f'{tn:4s} {lab:10s} U={"".join(U)} N={N}: proj {pr}  ker top1..3 {tops}', flush=True)
