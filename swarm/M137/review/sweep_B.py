"""Referee: one representative point in EVERY (B) stratum (2D strata of both stages, and every interval and cut point
of z == 0 in both stages): the referee's own faces (section K = 1, indep_faces.py) against M137's faces there.
At stage-2 points the stage-1 tops are also checked to be the constant forms, corrections included.

    swarm/sw run M137 swarm/M137/review/sweep_B.py > swarm/M137/review/sweep_B.txt
"""
import sys
import time
from fractions import Fraction as F
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))
import indep_run as IR  # noqa: E402
import b_cert as BC  # noqa: E402
import bspec  # noqa: E402

IF = IR.IF
t0 = time.time()


def compare(r, q, stage2, zero=False):
    qq = None if zero else q
    P0 = IF.Point(*IF.fam_B_hzero(r, qq)[:3])
    _, mine1 = IR.own(IF.fam_B_hzero(r, qq))
    tops_ok = True
    if stage2:
        tops_ok = all(sp.expand(mine1[n][2] - f) == 0 for n, f in IR.EXPECT.items())
        _, mine = IR.own(IF.fam_B_hzero(r, qq), fix=IR.stage2_fix(P0))
    else:
        mine = mine1
    theirs = IR.m137_faces("Bh0", [r, 0 if zero else q], zero=zero, stage2=stage2)
    same = all(mine[n][0] == theirs[n][0] and sp.expand(mine[n][1] - theirs[n][1]) == 0 for n in IF.ROWS)
    return same, tops_ok


allok = True
n = 0
for stage2 in (False, True):
    E, G, rows, syms, tri, rmin = BC.analyse_stage(stage2)
    for kind, geom, c in BC.strata_list(rows, tri):
        u, v = c
        w = 1 - u - v
        if w <= 0 or u <= 0 or u / w <= rmin:
            continue
        r, q = BC.to_rq(c)
        same, tops_ok = compare(r, q, stage2)
        n += 1
        allok &= same and tops_ok
        if not (same and tops_ok):
            print(f"MISMATCH stage {2 if stage2 else 1} {kind} at (r,q)=({r},{q}): faces {same}, stage-1 tops {tops_ok}")
    print(f"(B) 2D stage {2 if stage2 else 1}: strata sampled so far {n}; all agree {allok} [{time.time() - t0:.0f}s]",
          flush=True)
# z == 0
for stage2 in (False, True):
    bspec.KEEP.clear()
    bspec.KEEP.add("mFFG")
    E = bspec.make(zero_z=True, stage2=stage2)
    S = E.all_rows(want=["C3", "L4_W11", "L5_W12", "L5_W21", "L4_H03", "L5_H04"], contractions=False)
    G = {nm: E.groups(S[nm]) for nm in BC.ROWS}
    rmin = F(1, 4) if stage2 else F(0)
    cuts = sorted({F(a[0] - b[0], 2 * (a[1] - b[1])) for nm in BC.ROWS for a in G[nm] for b in G[nm]
                   if a[1] != b[1] and F(a[0] - b[0], 2 * (a[1] - b[1])) > rmin})
    bounds = [rmin] + cuts
    reps = []
    for i, a in enumerate(bounds):
        b = bounds[i + 1] if i + 1 < len(bounds) else None
        reps.append((a + b) / 2 if b is not None else a + 1)
        if b is not None:
            reps.append(b)
    m = 0
    for r in reps:
        same, tops_ok = compare(r, None, stage2, zero=True)
        m += 1
        allok &= same and tops_ok
        if not (same and tops_ok):
            print(f"MISMATCH z==0 stage {2 if stage2 else 1} r={r}: faces {same}, stage-1 tops {tops_ok}")
    print(f"(B) z==0 stage {2 if stage2 else 1}: {m} strata sampled; all agree {allok} [{time.time() - t0:.0f}s]",
          flush=True)
print("ALL STRATA AGREE:", allok, f"total {time.time() - t0:.0f}s")
