"""Exploration (not used in a proof): the branch 1 + t^2 = 0 of Theorem D' (t = +-i, constant), cubic strain curve
c = c0 + t E/m + c2/m^2 + c3/m^3, planar jets random rationals, t kept as a symbol and reduced with t^2 = -1.
Prints the Newton data at m -> infinity and writes angleD_T0_<seed>.sing (ring Q(i)[v,m]).
Usage: python3 angleD_T0.py [seed]"""
import sys, random
from fractions import Fraction as Fr
from lp import *
import angleD as AD

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
tv = ("t", (0, 0))
def specialise(seed, tmode):
    random.seed(seed)
    allv = set()
    for pol in (AD.L1, AD.L2, AD.DL1, AD.DL2, AD.E13g, AD.E12g): allv |= pol.vars()
    planar = sorted(vr for vr in allv if vr[0] in AD.PLANAR or vr[0] == "E")
    val = {}
    for vr in planar:
        if vr == tv: continue
        x = Fr(random.randint(-9, 9), random.randint(1, 7))
        if x == 0: x = Fr(1, 3)
        if vr[0] == "E": x = abs(x)
        if vr[0] == "t": x = Fr(0)
        val[vr] = LP.const(x)
    return planar, val
AD.specialise = specialise

def red(pol):
    """reduce with t^2 = -1"""
    out = LP()
    for mono, c in pol.d.items():
        d = dict(mono); e = d.pop(tv, 0)
        sgn = -1 if (e // 2) % 2 else 1
        if e % 2: d[tv] = 1
        out = out + LP({tuple(sorted(d.items())): c * sgn})
    return out

Za, Zb, Delta, W, K = AD.relations(seed, 1)
vv, mv = ("v", ()), ("m", ())
def newton(pol, sign=+1):
    out = {}
    for mono in pol.d:
        d = dict(mono); i, j = d.get(vv, 0), d.get(mv, 0)
        out[i] = max(out.get(i, j), j) if sign > 0 else min(out.get(i, j), j)
    return [out.get(i) for i in range(max(out), -1, -1)]
Dl = red(Delta)
print("Delta: top m-degree", newton(clear_neg(Dl)[0]), "min", newton(clear_neg(Dl)[0], -1), "cleared", clear_neg(Dl)[1])
res = {}
for nm, Z in (("Za", Za), ("Zb", Zb)):
    num, mins = clear_neg(red(Z.num))
    res[nm] = num
    print(nm, ": Delta^%d, %d terms, cleared %s" % (Z.e, len(num.d), mins))
    print("    max deg_m per v^i (top..0):", newton(num, +1))
ren = lambda var: var[0]
with open("angleD_T0_%d.sing" % seed, "w") as fh:
    fh.write("ring R = (0,t),(v,m),dp; minpoly = t2+1;\n")
    fh.write("poly Za = %s;\n" % to_singular(res["Za"], ren))
    fh.write("poly Zb = %s;\n" % to_singular(res["Zb"], ren))
    fh.write("poly Del = %s;\n" % to_singular(clear_neg(Dl)[0], ren))
    fh.write('"gcd(Za,Zb):"; gcd(Za,Zb);\n"gcd(Za,Del):"; gcd(Za,Del); "gcd(Zb,Del):"; gcd(Zb,Del);\n')
    fh.write("quit;\n")
