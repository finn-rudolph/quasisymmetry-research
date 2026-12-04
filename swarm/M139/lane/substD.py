"""Exact test of step (ii) in the proof of Theorem D (the reduction of a general strain curve to the cubic one).
For the QUARTIC curve Phi = c0 + t E n + c2 n^2 + c3 n^3 + c4 n^4 (n = 1/m) the relations Z_a, Z_b are computed directly
(angleQ.py, random rational jets) and compared, at m = 1/n0 for several rational n0 and identically in v, with the
CUBIC relations (angleD.py) evaluated at the jets of
    c0^ = c0 - n0^4 c4,   (t E)^ = t E + 4 n0^3 c4,   c2^ = c2 - 6 n0^2 c4,   c3^ = c3 + 4 n0 c4
(the cubic Taylor polynomial of Phi at n0, re-expanded at 0; n0 is treated as a constant when taking y,z-jets).
Usage: python3 substD.py [seed]"""
import sys, random
from fractions import Fraction as Fr
from lp import *
import angleD as AD
import angleQ as AQ

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
random.seed(seed)
mv, vv = ("m", ()), ("v", ())
# random rational values for all planar jets of the quartic problem
allv = set()
for pol in (AQ.L1, AQ.L2, AQ.DL1, AQ.DL2, AQ.E13g, AQ.E12g): allv |= pol.vars()
planarQ = sorted(vr for vr in allv if vr[0] in AQ.PLANAR or vr[0] == "E")
valQ = {}
for vr in planarQ:
    x = Fr(random.randint(-9, 9), random.randint(1, 7))
    if x == 0: x = Fr(1, 3)
    if vr[0] == "E": x = abs(x)
    valQ[vr] = LP.const(x)
AQ.specialise = lambda seed, tmode: (planarQ, valQ)
ZaQ, ZbQ, DeltaQ, WQ, KQ = AQ.relations(seed, 2)

allv = set()
for pol in (AD.L1, AD.L2, AD.DL1, AD.DL2, AD.E13g, AD.E12g): allv |= pol.vars()
planarD = sorted(vr for vr in allv if vr[0] in AD.PLANAR or vr[0] == "E")
E = AQ.E
def jet(expr, i, j):
    for _ in range(i): expr = AQ.dpl(expr, 0)
    for _ in range(j): expr = AQ.dpl(expr, 1)
    return expr
def at(pol, m0):
    """substitute m = m0 (rational); result is a polynomial in v"""
    return pol.subs({mv: LP.const(m0)})
ok = True
for n0 in (Fr(2, 3), Fr(-5, 4), Fr(7, 2)):
    c4 = AQ.V("c4", (0, 0))
    hat = {"c0": AQ.c_(0, 0) - n0**4 * c4, "t": AQ.t_(0, 0) + 4 * n0**3 * c4 * E**-1,
           "c2": AQ.V("c2", (0, 0)) - 6 * n0**2 * c4, "c3": AQ.V("c3", (0, 0)) + 4 * n0 * c4}
    valD = {}
    for vr in planarD:
        name, idx = vr
        if name in hat:
            e = jet(hat[name], *idx).subs(valQ)
            assert not e.vars()
            valD[vr] = e
        else:
            valD[vr] = valQ[vr]            # E and the jets of p
    AD.specialise = lambda seed, tmode, planarD=planarD, valD=valD: (planarD, valD)
    ZaD, ZbD, DeltaD, WD, KD = AD.relations(seed, 2)
    m0 = 1 / n0
    dQ, dD = at(DeltaQ, m0), at(DeltaD, m0)
    good = (dQ == dD) and not dQ.iszero()
    for ZQ, ZD in ((ZaQ, ZaD), (ZbQ, ZbD)):
        lhs = at(ZQ.num, m0) * dD ** ZD.e
        rhs = at(ZD.num, m0) * dQ ** ZQ.e
        good &= (lhs == rhs) and not lhs.iszero()
    good &= (at(WQ.num, m0) == at(WD.num, m0)) and (at(KQ.num, m0) == at(KD.num, m0))
    ok &= good
    print("n0 = %-5s: Delta, W, K, Z_a, Z_b of the quartic curve at m = 1/n0 (all v) = cubic relations at the re-expanded jets: %s" % (n0, good))
assert ok
print("reduction to the cubic strain curve (Theorem D, step (ii)) confirmed exactly, seed", seed)
