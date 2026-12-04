"""Exact test, on a QUARTIC strain curve c = c0 + t E/m + c2/m^2 + c3/m^3 + c4/m^4 (angleQ.py, random rational jets),
of the statements about general Phi used in Theorems D and D': the fourth Taylor coefficient c4 does not change
 (a) the generic top m-degrees and upper-edge coefficients of Z_a, Z_b,
 (b) on t = +-i (constant):  the m-degrees [1,3,4,6] of Z_b and its coefficient of v^0 m^6,
 (c) on P = 0 (c0 = -p_z/p_y): the m-degrees [0,1,2,3], [1,2,3,4] and the top coefficients,
 (d) on S = 0 (d_y c0 = -2(p_z + c0 p_y)): the m-degrees [2,3,4,4], [4,4,5,5] and the coefficients of v^3.
Usage: python3 poleQ.py [seed]"""
import sys, random
from fractions import Fraction as Fr
from lp import *
import angleQ as AQ

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
mv, vv, tv = ("m", ()), ("v", ()), ("t", (0, 0))
allv = set()
for pol in (AQ.L1, AQ.L2, AQ.DL1, AQ.DL2, AQ.E13g, AQ.E12g): allv |= pol.vars()
planar = sorted(vr for vr in allv if vr[0] in AQ.PLANAR or vr[0] == "E")
E, py, pz = AQ.E, AQ.p_(1, 0), AQ.p_(0, 1)
c0, t = AQ.c_(0, 0), AQ.t_(0, 0)

def randvals(rng, skip=()):
    val = {}
    for vr in planar:
        if vr in skip: continue
        x = Fr(rng.randint(-9, 9), rng.randint(1, 7))
        if x == 0: x = Fr(1, 3)
        if vr[0] == "E": x = abs(x)
        val[vr] = LP.const(x)
    return val
def run(val):
    AQ.specialise = lambda seed, tmode: (planar, val)
    return AQ.relations(seed, 2)
def tops(pol):
    top = {}
    for mono in pol.d:
        d = dict(mono); i, j = d.get(vv, 0), d.get(mv, 0)
        if i not in top or j > top[i]: top[i] = j
    out = {i: LP() for i in top}
    for mono, c in pol.d.items():
        d = dict(mono); i, j = d.get(vv, 0), d.get(mv, 0)
        if j == top[i]: out[i] = out[i] + LP({tuple((x, e) for x, e in mono if x not in (vv, mv)): c})
    return [top.get(i) for i in (3, 2, 1, 0)], [out.get(i, LP()) for i in (3, 2, 1, 0)]
def red_i(pol):
    acc = {}
    for mono, c in pol.d.items():
        d = dict(mono); e = d.pop(tv, 0)
        if (e // 2) % 2: c = -c
        if e % 2: d[tv] = 1
        key = tuple(sorted(d.items()))
        acc[key] = acc.get(key, 0) + c
    return LP({k: c for k, c in acc.items() if c != 0})
def jet(expr, i, j):
    for _ in range(i): expr = AQ.dpl(expr, 0)
    for _ in range(j): expr = AQ.dpl(expr, 1)
    return expr
ev = lambda expr, val: expr.subs(val)
T = 1 + t * t
P = pz + c0 * py
S = AQ.c_(1, 0) + 2 * P
c2 = AQ.V("c2", (0, 0))
rng = random.Random(seed)
ok = True

# (a) generic
val = randvals(rng)
Za, Zb, Delta, W, K = run(val)
da, ca = tops(Za.num); db, cb = tops(Zb.num)
ga = [-16 * py * t * P**2 * T**3 * E**-1, -16 * S * t * T**2 * P**3 * E**-3, 16 * S**2 * T**2 * P**3 * E**-4, -4 * t * T * P**3 * S**3 * E**-5]
gb = [16 * t * P**3 * T**3 * E**-3, 8 * S * (3 * t * t + 1) * T**2 * P**3 * E**-4, -36 * t * S**2 * T**2 * P**3 * E**-5, 2 * T * (5 * t * t + 3) * P**3 * S**3 * E**-6]
a = (da == [2, 4, 5, 6] and db == [4, 5, 6, 7] and all(x == ev(y, val) for x, y in zip(ca, ga)) and all(x == ev(y, val) for x, y in zip(cb, gb)))
print("(a) generic: degrees and upper-edge coefficients as for the cubic:", a); ok &= a

# (b) t = +-i constant: t symbolic, its derivatives zero
val = randvals(rng, skip=(tv,))
for vr in planar:
    if vr[0] == "t" and vr != tv: val[vr] = LP()
Za, Zb, Delta, W, K = run(val)
db, cb = tops(red_i(Zb.num)); dD, cD = tops(red_i(Delta))
b = (db == [1, 3, 4, 6] and cb[3] == red_i(ev(-16 * t * c2 * P**3 * S**3 * E**-7, val)) and dD[3] == 1 and cD[3] == red_i(ev(8 * t * c2 * P * P * E**-3, val)))
print("(b) t^2 = -1: Z_b degrees [1,3,4,6], coefficient of v^0 m^6 = -16 t c2 P^3 S^3 / E^7, Delta = 8 t c2 P^2 m / E^3 + ...:", b); ok &= b

# (c) P = 0: c0 = -p_z/p_y
val = randvals(rng)
base = -pz * py**-1
for vr in planar:
    if vr[0] == "c0": val[vr] = ev(jet(base, *vr[1]), val)
Za, Zb, Delta, W, K = run(val)
da, ca = tops(Za.num); db, cb = tops(Zb.num)
J = pz * AQ.p_(2, 0) - py * AQ.p_(1, 1)
ga = [-16 * t * E * T**4 * py**3, 36 * J * py * T**4, -24 * t * J**2 * T**3 * E**-1 * py**-1, 5 * J**3 * T**3 * E**-2 * py**-3]
gb = [16 * t * t * T**4 * py**3, -60 * t * J * py * T**4 * E**-1, 24 * (2 * t * t + 1) * J**2 * T**3 * E**-2 * py**-1, -11 * t * J**3 * T**3 * E**-3 * py**-3]
c = (da == [0, 1, 2, 3] and db == [1, 2, 3, 4] and all(x == ev(y, val) for x, y in zip(ca, ga)) and all(x == ev(y, val) for x, y in zip(cb, gb)))
print("(c) P = 0: degrees [0,1,2,3], [1,2,3,4] and top coefficients as for the cubic:", c); ok &= c

# (d) S = 0: c0^(i,j), i >= 1, from d_y c0 = -2 (p_z + c0 p_y)
val = randvals(rng)
cache = {}
def rule(i, j):
    if (i, j) in cache: return cache[(i, j)]
    if i == 0: r = AQ.c_(0, j)
    elif i == 1: r = jet(-2 * (pz + c0 * py), 0, j)
    else:
        r = AQ.dpl(rule(i - 1, j), 0)
        bad = [vr for vr in r.vars() if vr[0] == "c0" and vr[1][0] > 0]
        r = r.subs({vr: rule(*vr[1]) for vr in bad}) if bad else r
    cache[(i, j)] = r
    return r
for vr in planar:
    if vr[0] == "c0" and vr[1][0] > 0: val[vr] = ev(rule(*vr[1]), val)
Za, Zb, Delta, W, K = run(val)
da, ca = tops(Za.num); db, cb = tops(Zb.num)
d = (da == [2, 3, 4, 4] and db == [4, 4, 5, 5] and cb[0] == ev(16 * t * P**3 * T**3 * E**-3, val) and ca[0] == ev(-16 * py * t * P**2 * T**3 * E**-1, val))
print("(d) S = 0: degrees [2,3,4,4], [4,4,5,5]; coefficients of v^3 as for the cubic:", d); ok &= d
assert ok
print("quartic strain curve: c4 does not enter the Newton data used in Theorems D, D' (seed %d)" % seed)
