"""M166 negative control of extls.c2_ext's resultant test: at the theta-fixed rank-J_- = 1 point of
runs/fixoddr4_s1_p65521.txt the two raw quadrics are proportional (common factor); their resultant along the random
kernel line must be 0, while the recombined pair (quadric, cubic) has a nonzero one.
Usage: swarm/sw run M166 swarm/M166/work/c2control.py   (output: runs/c2control.txt)"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import m166lib as L  # noqa: E402
import extls  # noqa: E402
import flint  # noqa: E402
import random  # noqa: E402

p = 65521
for line in open(os.path.join(os.path.dirname(__file__), "..", "runs", "fixoddr4_s1_p65521.txt")):
    if line.startswith("KAPPA "):
        kap = {kv.split("=")[0]: int(kv.split("=")[1]) for kv in line.split()[1:]}
    elif line.startswith("P "):
        P = {kv.split("=")[0]: int(kv.split("=")[1]) for kv in line.split()[1:]}
        break
S, R = L.sym()
phi = flint.nmod_poly([0, 1], p)          # F = F_p (theta = 0)
F = extls.Fld(phi, p)
prep = extls.prepare(R, S.names, kap, (), p)
gens = extls.coeffs_at(F, prep, [])
Pv = [F.c(P[x]) for x in L.CHART]
print("c2_ext:", extls.c2_ext(F, gens, Pv, seed=1))
# raw quadrics (no recombination) along the same kind of random line
J = [[None] * 7 for _ in range(6)]
for i in range(7):
    val = extls.eval_series(F, gens, [[Pv[k], F.one if k == i else F.zero] for k in range(7)], 1)
    for n in range(6):
        J[n][i] = val[n][1]
K, _ = extls.kernel(F, J)
Ls, _ = extls.kernel(F, [[J[n][i] for n in range(6)] for i in range(7)])
rnd = random.Random(5)
A = [rnd.randrange(1, p) for _ in range(3)]; B = [rnd.randrange(1, p) for _ in range(3)]
def comb(c):
    return [sum((F.mul(F.c(c[a]), K[a][i]) for a in range(3)), F.zero) % F.phi for i in range(7)]
vals = [[], []]
for y in (0, 1, 2):
    v = comb([(A[a] + y * B[a]) % p for a in range(3)])
    val = extls.eval_series(F, gens, [[Pv[k], v[k], F.zero] for k in range(7)], 2)
    for i in range(2):
        vals[i].append(sum((F.mul(Ls[i][n], val[n][2]) for n in range(6)), F.zero) % F.phi)
polys = [extls._interp(F, [0, 1, 2], vs) for vs in vals]
r = extls.sylvester_res(F, polys[0], polys[1])
print("CONTROL raw proportional quadrics: resultant along a random line = %s (must be 0)" % r)
