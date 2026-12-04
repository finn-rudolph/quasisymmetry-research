"""Check (exact, symbolic) for Theorem D: strain curve c = c0 + t E/m + c2/m^2 + c3/m^3; c0, t, c2, c3 arbitrary
planar functions (python3 angleD_sym.py 2 -> angleD_sym_2.pkl, several minutes; with argument 1: constant t).  The upper edges of the Newton polygons of
Z_a, Z_b at m -> infinity are those of Theorem C: c2, c3 do not enter."""
import pickle, sys
from lp import *
from angleC import p_, c_, t_, V
tmode = int(sys.argv[1]) if len(sys.argv) > 1 else 2      # 1: constant t, 2: t(y,z)
Za, ea, Zb, eb, Delta, Wn, Kn = pickle.load(open("angleD_sym_%d.pkl" % tmode, "rb"))
allv = Za.vars() | Zb.vars()
print("tmode", tmode, "; jets of t present:", sorted(v[1] for v in allv if v[0] == "t"), "; of c2:", len([v for v in allv if v[0] == "c2"]), "; of c3:", len([v for v in allv if v[0] == "c3"]))
print("terms:", len(Za.d), len(Zb.d), "; powers of Delta:", ea, eb)
m, v, E = V("m"), V("v"), V("E")
t = t_(0, 0); T = 1 + t * t
py, pz = p_(1, 0), p_(0, 1)
P = pz + c_(0, 0) * py
S = c_(1, 0) + 2 * P
vv, mv = ("v", ()), ("m", ())
def topcoeffs(pol):
    top = {}
    for mono in pol.d:
        d = dict(mono); i, j = d.get(vv, 0), d.get(mv, 0)
        if i not in top or j > top[i]: top[i] = j
    out = {i: LP() for i in top}
    for mono, c in pol.d.items():
        d = dict(mono); i, j = d.get(vv, 0), d.get(mv, 0)
        if j == top[i]:
            rest = tuple((x, e) for x, e in mono if x not in (vv, mv))
            out[i] = out[i] + LP({rest: c})
    return top, out
def degm(pol):
    return max(dict(mm).get(mv, 0) for mm in pol.d)
ta, ca = topcoeffs(Za); tb, cb = topcoeffs(Zb)
dD = degm(Delta)
Dtop = LP()
for mono, c in Delta.d.items():
    if dict(mono).get(mv, 0) == dD: Dtop = Dtop + LP({tuple((x, e) for x, e in mono if x != mv): c})
ok = (dD == 2 and Dtop == 2 * T * E**-2 * P * P)
ok &= ([ta[i] for i in (3, 2, 1, 0)] == [2, 4, 5, 6] and [tb[i] for i in (3, 2, 1, 0)] == [4, 5, 6, 7])
E5, E6 = E**5, E**6
ok &= ca[3] * E5 == -16 * py * t * P**2 * T**3 * E**4 and ca[2] * E5 == -16 * S * t * E**2 * T**2 * P**3
ok &= ca[1] * E5 == 16 * E * S**2 * T**2 * P**3 and ca[0] * E5 == -4 * t * T * P**3 * S**3
ok &= cb[3] * E6 == 16 * t * E**3 * P**3 * T**3 and cb[2] * E6 == 8 * S * (3 * t * t + 1) * E**2 * T**2 * P**3
ok &= cb[1] * E6 == -36 * E * t * S**2 * T**2 * P**3 and cb[0] * E6 == 2 * T * (5 * t * t + 3) * P**3 * S**3
# closed form of Delta for a general strain curve c = Phi(1/m): with phi1 = n Phi_n, P1 = p_z + c p_y,
#   Delta = 2 (1 + F m^2 phi1^2) [ F m^2 (P1 - p_y phi1)^2 - p_y^2 (1 + F m^2 phi1^2) ]      (no v)
def cj(name, i, j): return V(name, (i, j))
cc = c_(0, 0) + t * E * m**-1 + cj("c2", 0, 0) * m**-2 + cj("c3", 0, 0) * m**-3
phi1 = t * E * m**-1 + 2 * cj("c2", 0, 0) * m**-2 + 3 * cj("c3", 0, 0) * m**-3
P1 = pz + cc * py
Fm2 = E**-2 * m * m
okD = (Delta == 2 * (1 + Fm2 * phi1 * phi1) * (Fm2 * (P1 - py * phi1) * (P1 - py * phi1) - py * py * (1 + Fm2 * phi1 * phi1)))
okD &= vv not in Delta.vars()
print("Delta = 2(1 + F m^2 phi1^2)[F m^2 (P1 - p_y phi1)^2 - p_y^2 (1 + F m^2 phi1^2)], phi1 = n dPhi/dn; no v:", okD)
ok &= okD
print("cubic strain curve: top degrees in m [2,4,5,6] (Z_a), [4,5,6,7] (Z_b), leading part of Delta = 2 T F m^2 P^2,")
print("   and the upper-edge coefficients are exactly those of Theorem C (no c2, c3):", ok)
assert ok
# consistency: with c2 = c3 = 0 the cubic relations are those of Theorem C (angleC_sym_2.pkl)
import os
if tmode == 2 and os.path.exists("angleC_sym_2.pkl"):
    ZaC, eaC, ZbC, ebC, DeltaC, WC, KC = pickle.load(open("angleC_sym_2.pkl", "rb"))
    kill = lambda pol: LP({mono: c for mono, c in pol.d.items() if not any(x[0] in ("c2", "c3") for x, e in mono)})
    same = (kill(Za) == ZaC and kill(Zb) == ZbC and kill(Delta) == DeltaC and ea == eaC and eb == ebC)
    print("with c2 = c3 = 0 the cubic Z_a, Z_b, Delta are exactly those of Theorem C:", same)
    assert same
