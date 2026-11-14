"""Validate m12lib (general linearisation, no bgrel) against P1's construction at seed A, then compare top-block
ranks at the seed with ranks at random jets.
usage: test_general.py N [nrand]
"""
import sys, time
import numpy as np
from m12lib import (S3, build, rank, seed_background, random_background, jets_from, P)

N = int(sys.argv[1]); nrand = int(sys.argv[2]) if len(sys.argv) > 2 else 2


def report(label, jets, unknowns):
    t0 = time.time()
    M, meta, _ = build(jets, N, unknowns)
    deg = np.array([sum(m[1]) for m in meta])
    nc = M.shape[1]
    r = rank(M)
    proj = []
    for K in range(N + 1):
        hi = deg > K
        proj.append((nc - r) - (int(hi.sum()) - rank(M[:, hi])))
    tops = []
    for top in (1, 2, 3, 4):
        hi = deg > N - top
        tops.append(int(hi.sum()) - rank(M[:, hi]))
    print(f'{label:28s} unk={"".join(unknowns)} rank {r}/{nc}, ker {nc - r}; proj {proj}; ker top1..4 {tops}'
          f'  ({time.time() - t0:.0f}s)', flush=True)


bgA = jets_from(seed_background(N, 'A'))
for unk in (('E', 'F', 'L', 'c'), ('E', 'F', 'L'), ('E', 'F')):
    report('seed A', bgA, unk)
rng = np.random.default_rng(12)
for trial in range(nrand):
    for structured, sdep in ((True, True), (True, False), (False, True)):
        bg = jets_from(random_background(N + 3, rng, structured=structured, s_dep=sdep))
        for unk in (('E', 'F', 'L', 'c'), ('E', 'F', 'L'), ('E', 'F')):
            report(f'random str={int(structured)} s={int(sdep)} #{trial}', bg, unk)
