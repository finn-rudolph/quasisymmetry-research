"""Referee control of the lane's m166lib.ls_test with a NON-trivial surface: DR2 replaced by (1+t)*DR1.
Then Z' = V(R0..R3, DR1) is >= 2-dimensional at every point, but no constant combination of the six generators vanishes
identically (the left-kernel combination is (t0 - t)*DR1), so g == 0 must come out of the arc corrections, not from
l.N == 0.  (The lane's own control, DR2 -> DR1, has l.N == 0 identically.)  Also my Singular check with --control.
Usage: python swarm/M166/review/lscontrol2.py TRANSCRIPT P_MOD"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "work"))
import m166lib as L  # noqa: E402
from sing_local import read_point  # noqa: E402

path, p = sys.argv[1], int(sys.argv[2])
kap, P = read_point(path)
orig = L.gens_modp


def patched(kappa, p_, keep=L.CHART):
    ctx, polys = orig(kappa, p_, keep)
    t = ctx.gens()[list(ctx.names()).index("t")]
    return ctx, polys[:5] + [polys[4] * (t + 1)]


L.gens_modp = patched
print(os.path.basename(path), "p", p)
for seed in (1, 2):
    print("  control (DR2 -> (1+t) DR1), direction seed %d: ls_test ->" % seed, L.ls_test(kap, P, p, kmax=7, seed=seed))
L.gens_modp = orig
print("  true system: ls_test ->", L.ls_test(kap, P, p, kmax=7, seed=1))
