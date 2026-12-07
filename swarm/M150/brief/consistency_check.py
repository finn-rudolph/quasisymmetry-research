"""Augmented rank of R1..R7 as an affine system in the five level-5 constants m = (hFFFF, mFFF, mFFG, mFGG, mGGG),
at random rational chart points and random other constants: rank A, rank [A|b]
 (i) with h_FFF random; (ii) with h_FFF chosen so that R0 = 0 (i.e. h_FFF = Xi_4(P)).
Run: swarm/sw run M150 swarm/M150/brief/consistency_check.py"""
import sys, random
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rank_check import L, laurent, LV5, rank, rnd  # noqa: E402
random.seed(1501)


def aug(pt):
    M = []
    for r in laurent.ROWS[1:]:
        base = dict(pt, **{k: 0 for k in LV5})
        b0 = laurent.ev(L.chart[r], base)
        M.append([laurent.ev(L.chart[r], dict(base, **{k: 1})) - b0 for k in LV5] + [b0])
    return rank([row[:5] for row in M]), rank(M)


for trial in range(3):
    pt = {n: rnd() for n in laurent.ALL}
    print(f"trial {trial} (i) random h_FFF: rank A, rank [A|b] =", aug(pt))
    # R0 = Xi4 - hFFF, linear in hFFF with coefficient -1
    p = dict(pt, hFFF=0)
    xi = laurent.ev(L.chart["R0_Xi"], p)
    p["hFFF"] = xi
    assert laurent.ev(L.chart["R0_Xi"], p) == 0
    print(f"trial {trial} (ii) h_FFF = Xi_4(P): rank A, rank [A|b] =", aug(p))
