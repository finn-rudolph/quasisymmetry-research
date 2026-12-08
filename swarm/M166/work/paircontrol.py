"""M166 positive control of the global test: with DR2 replaced by DR1, Z' = V(R0,R1,R2,R3,DR1) has 2-dim components
(5 equations in 7 unknowns) through a planted point; a coordinate-pair cut at random values must then be NOT unit.
Usage: swarm/sw run M166 swarm/M166/work/paircontrol.py   (output: runs/paircontrol.txt)"""
import os
import random
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import m166lib as L  # noqa: E402
import flint  # noqa: E402

p = 65521
rnd = random.Random(3)
low = {k: rnd.randrange(1, p) for k in L.LOW}
P = {x: rnd.randrange(1, p) for x in L.CHART}
B, n = L.affine_system(P, low, p)
sol = flint.nmod_mat(B, p).solve(flint.nmod_mat([[(-x) % p] for x in n], p))
kap = dict(low); kap.update({h: int(sol[j, 0]) for j, h in enumerate(L.HI)})
print("generators at P:", L.check_point(kap, P, p))
ctx, polys = L.gens_modp(kap, p)
ctl = polys[:5]
rv = random.Random(77)
for x, y in (("t", "c"), ("t", "a"), ("u", "v")):
    vals = (rv.randrange(1, p), rv.randrange(1, p))
    st, info = L.pair_cut(ctl, ctx, x, y, vals, p, timeout=600, threads=4, tag="ctl")
    print("CONTROL (R0,R1,R2,R3,DR1) pair (%s,%s) = %s: %s  %s" % (x, y, vals, st, info), flush=True)
    st, info = L.pair_cut(polys, ctx, x, y, vals, p, timeout=600, threads=4, tag="ctl")
    print("REAL    (all six)         pair (%s,%s) = %s: %s  %s" % (x, y, vals, st, info), flush=True)
