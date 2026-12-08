# Usage: swarm/sw run M166 swarm/M166/work/lscontrol.py   (output: runs/lscontrol.txt)
"""negative control of ls_test: plant P in Z(kappa) (random low constants, the six high ones solved), then
ls_test with the generators (R0,R1,R2,R3,DR1,DR1): must give no nonzero coefficient."""
import sys, os, random
sys.path.insert(0, "swarm/M166/work")
import m166lib as L
import flint
p = 65521
rnd = random.Random(3)
low = {k: rnd.randrange(1, p) for k in L.LOW}
P = {x: rnd.randrange(1, p) for x in L.CHART}
B, n = L.affine_system(P, low, p)
sol = flint.nmod_mat(B, p).solve(flint.nmod_mat([[(-x) % p] for x in n], p))
kap = dict(low); kap.update({h: int(sol[j, 0]) for j, h in enumerate(L.HI)})
print("generators at P:", L.check_point(kap, P, p))
os.environ.pop("M166_LS_CONTROL", None)
print("rank-6 point, ls_test (real system):", L.ls_test(kap, P, p, kmax=5))
os.environ["M166_LS_CONTROL"] = "1"
print("control (DR2 -> DR1):", L.ls_test(kap, P, p, kmax=6, seed=1), L.ls_test(kap, P, p, kmax=6, seed=2))
