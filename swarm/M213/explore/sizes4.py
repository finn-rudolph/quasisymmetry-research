"""M213 exploration: sizes of the degree-4 stages (referee control of swarm/M205/REVIEW.md, extended)."""
import sys, time
sys.path.insert(0, "lean-pressure/gen")
import pressure_input_tables as t
from pressure_input_tables import *

t0 = time.time()
P = PIns()
old = P.b
P.b = lambda i, j: var(30 + j if j else 39) if i + j == 4 else old(i, j)
I = Ins(4, P)
def mul(x, y): return mulO(4, x, y)
s = addO(cO(P.pp2), mul(cO(P.pp), mean2O(I.density)))
h4 = mul(cstO(4, const(-1)), mul(s, powO(4, qO, 2)))
I.density = addO(I.density, h4)
I.longitudinal = addO(I.longitudinal, h4)
f = hcO(3, mul(slopeO(3, P), I.density))
a = mul(cstO(9, pscale(P.ni, -1)), addO(mul(cO(const(10)), RO(f)), RO(RO(RO(f)))))
def pair(m, i, j):
    x, y = harmonicO(m)
    return addO(mul(cO(var(i)), x), mul(cO(var(j)), y))
modes = addO(mul(qO, pair(1, 23, 40)), pair(3, 24, 41))
I.radial = addO(I.radial, addO(a, modes))
RS.extend([(11, var(42)), (18, var(43))])
ALLOWED.update([11, 18, 31, 32, 33, 34, 38, 39])
st = stages()
print("stages3 done", time.time() - t0, flush=True)
X3 = st["X3"]
print("X3", [size(c) for c in X3], "N", [c[0] for c in X3])
print("PUX", size(st["PUX"]), "PVX", size(st["PVX"]))
t1 = time.time()
TT = mulO(B, cstO(4, const(1)), hcO(4, eulerO(4, I, X3)))
print("TT", size(TT), TT[0], time.time() - t1, flush=True)
Y = (X3[0], X3[1], subO(X3[2], TT))
t1 = time.time()
A = mulR(B, I.k2i, hcO(4, longO(4, I, Y)))
print("A", size(A), A[0], time.time() - t1, flush=True)
Z = (addO(Y[0], A), Y[1], Y[2])
t1 = time.time()
Bj = mulR(B, I.k, intVO(24, hcO(3, jacO(3, I, Z))))
print("B", size(Bj), Bj[0], time.time() - t1, flush=True)
F = (Z[0], subO(Z[1], Bj), Z[2])
print("F", [size(c) for c in F], [c[0] for c in F])
t1 = time.time()
W = WO(4, I, F)
print("W", [size(c) for c in W], [c[0] for c in W], time.time() - t1, flush=True)
PU = PuOf(4, I, W, F); PV = PvOf(4, I, W, F)
print("PU", size(PU), PU[0], "PV", size(PV), PV[0], time.time() - t1, flush=True)
J = jet("C43")
T = termOf(4, PU, PV, 4)
print("C43 ok 360:", entry_ok(T, (0, 3), J, 360, 0), "359:", entry_ok(T, (0, 3), J, 359, 0))
# needed entries
pu04 = PU[1].get((0, 4), {}); pv13 = PV[1].get((1, 3), {})
print("entries Pu[0,4]", len(pu04), "Pv[1,3]", len(pv13), "jet", len(J))
# key distribution of F
for c, name in zip(F, "NLT"):
    byu = {}
    for (i, j), p in c[1].items():
        byu[i] = byu.get(i, 0) + len(p)
    print("F", name, "terms by u-degree", sorted(byu.items()))
for nm, c in (("PU", PU), ("PV", PV)):
    byk = {k: len(p) for k, p in c[1].items()}
    print(nm, sorted(byk.items()))
print("total", time.time() - t0)
