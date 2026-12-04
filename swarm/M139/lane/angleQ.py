"""[angleQ.py: generated from angleD.py; QUARTIC strain curve c = c0 + t E/m + c2/m^2 + c3/m^3 + c4/m^4; used only by substD.py]
Exploration: the constant-angle hypotheses  beta' = t * alpha  (t a u-invariant function; t = 0 is Question B,
t = infinity the area condition).  In the shell chart (x,y,z) = (chi,tau,psi) of Section 4.2 the hypothesis reads
        c = c0(y,z) + t(y,z) e^{-p} / m ,
so the only x-dependent unknown is m.  As in Section 3: (E11g) and (E23g) (after inserting Dv from (E32g)) are two
first-order relations, linear in (w,k); (E13g) and (E12g) then give two polynomial relations Z_a, Z_b in (v,m).
This script builds everything symbolically up to the linear system, then specialises the planar jets to random
rationals and computes Z_a, Z_b in Q[v,m] exactly; it prints their Newton polygons at m -> infinity and m -> 0.
Usage: python3 angleC.py [seed] [tmode]     tmode: 0 -> t = 0 (must reproduce Section 3), 1 -> constant t, 2 -> t(y,z)
"""
import sys, random
from fractions import Fraction as Fr
from lp import *

def V(n, idx=()): return LP.var((n, idx))
m, v, w, k, E = V("m"), V("v"), V("w"), V("k"), V("E")
DV, Dw, Dk = V("DV"), V("Dw"), V("Dk")
def p_(i, j): return V("p", (i, j))
def c_(i, j): return V("c0", (i, j))
def t_(i, j): return V("t", (i, j))
half = Fr(1, 2)
PLANAR = ("p", "c0", "t", "c2", "c3", "c4")

def dpl(pol, which):
    """derivative w.r.t. y (which=0) or z (which=1) of the planar jets and of E = e^{-p}"""
    r = LP()
    for var in pol.vars():
        name, idx = var
        if name in PLANAR:
            j = list(idx); j[which] += 1
            r = r + pol.diffvar(var) * V(name, tuple(j))
        elif name == "E":
            r = r - pol.diffvar(var) * E * (p_(1, 0) if which == 0 else p_(0, 1))
    return r
mv, vv, wv, kv = ("m", ()), ("v", ()), ("w", ()), ("k", ())
def Dop(pol):
    return dpl(pol, 0) + pol.diffvar(mv) * 2 * m * v + pol.diffvar(vv) * DV + pol.diffvar(wv) * Dw + pol.diffvar(kv) * Dk
def noder(pol):
    assert not ({vv, wv, kv} & pol.vars()), "operator applied to an expression containing v, w or k"
def Yop(pol):
    noder(pol); return dpl(pol, 0) + pol.diffvar(mv) * 2 * m * w

py, pz, pyy, pyz, pzz = p_(1, 0), p_(0, 1), p_(2, 0), p_(1, 1), p_(0, 2)
F = E**-2
c = c_(0, 0) + t_(0, 0) * E * m**-1 + V("c2", (0, 0)) * m**-2 + V("c3", (0, 0)) * m**-3 + V("c4", (0, 0)) * m**-4
def Nop(pol):
    noder(pol); return dpl(pol, 1) + c * dpl(pol, 0) + pol.diffvar(mv) * 2 * m * k

P1 = pz + c * py
cy, Dc, Nc = Yop(c), Dop(c), Nop(c)
s1, s2 = Dc + 2 * P1, cy + 2 * P1
NP1, DP1, YP1 = Nop(P1), Dop(P1), Yop(P1)
a = pyy - 2 * py * py
E11g = m**-1 * (a - 2 * py * w) + a + 2 * py * v - 2 * v * v + F * m * (NP1 + (cy + 2 * k) * P1) - half * F * m * m * s1 * s1
Psi = half * (4 * py * v + (1 + m**-1) * a - m * F * (NP1 - s2 * P1) + m * m * F * s1 * s1)        # = D v   (E32g)
Ds1 = Dop(s1).subs({("DV", ()): Psi})
E23g = -half * m * Ds1 + m * (py - 2 * v) * s1 + py * (k + s1) - P1 * w - DP1
L1, L2 = m * E11g, E23g
def lin(pol):
    """split pol = A*w + B*k + C (asserts linearity in w, k)"""
    A, B = pol.diffvar(wv), pol.diffvar(kv)
    assert not ({wv, kv} & (A.vars() | B.vars())), "not linear in (w,k)"
    C = pol.subs({wv: LP(), kv: LP()})
    assert (A * w + B * k + C - pol).iszero()
    return A, B, C
A11, A12, C1 = lin(L1)
A21, A22, C2 = lin(L2)
# derivatives of the two relations along B:  D(L_i) = A_i1 Dw + A_i2 Dk + (rest), with Dv = Psi
DL1 = Dop(L1).subs({("DV", ()): Psi}); DL2 = Dop(L2).subs({("DV", ()): Psi})
# the two remaining equations
Ds2 = Dop(s2)                                   # contains Dw
E13g = Dk - ((py - 2 * v) * k + (P1 - 2 * s2) * v + s1 * w - half * Ds2 + YP1)
DNc = Dop(Nc)                                   # contains Dk
Ns1 = DNc + 2 * P1 * Dc - s1 * cy + 2 * NP1     # N(Dc) = D(Nc) + 2 P1 Dc - s1 c_y
E12g = -(Dw + 2 * py * (v - w)) + (2 * w + py) * v - py * w + m * m * F * (-P1 * s1 + 2 * k * s1 + s1 * s2 + half * Ns1)
E12g = E12g.subs({("DV", ()): Psi}); E13g = E13g.subs({("DV", ()): Psi})

def specialise(seed, tmode):
    random.seed(seed)
    allv = set()
    for pol in (L1, L2, DL1, DL2, E13g, E12g): allv |= pol.vars()
    planar = sorted(vr for vr in allv if vr[0] in PLANAR or vr[0] == "E")
    val = {}
    for vr in planar:
        x = Fr(random.randint(-9, 9), random.randint(1, 7))
        if x == 0: x = Fr(1, 3)
        if vr[0] == "E": x = abs(x)
        if vr[0] == "t":
            if tmode == 0: x = Fr(0)
            elif tmode == 1 and vr[1] != (0, 0): x = Fr(0)
        val[vr] = LP.const(x)
    return planar, val

class Rat:
    """num / Delta^e, num in Q[v,m] (LP); Delta fixed"""
    Delta = None
    def __init__(self, num, e=0): self.num, self.e = num, e
    def __add__(self, o):
        if not isinstance(o, Rat): o = Rat(o if isinstance(o, LP) else LP.const(o))
        e = max(self.e, o.e)
        return Rat(self.num * Rat.Delta ** (e - self.e) + o.num * Rat.Delta ** (e - o.e), e)
    __radd__ = __add__
    def __neg__(self): return Rat(-self.num, self.e)
    def __sub__(self, o): return self + (-(o if isinstance(o, Rat) else Rat(o if isinstance(o, LP) else LP.const(o))))
    def __mul__(self, o):
        if not isinstance(o, Rat): o = Rat(o if isinstance(o, LP) else LP.const(o))
        return Rat(self.num * o.num, self.e + o.e)
    __rmul__ = __mul__

def rat_subs(pol, rules):
    """substitute Rat values for some variables of an LP (other variables stay)"""
    tot = Rat(LP())
    for mono, cf in pol.d.items():
        term = Rat(LP.const(cf))
        for vr, e in mono:
            if vr in rules:
                assert e > 0
                for _ in range(e): term = term * rules[vr]
            else:
                term = term * Rat(LP.var(vr, e))
        tot = tot + term
    return tot

def relations(seed, tmode, verbose=True):
    planar, val = specialise(seed, tmode)
    sp = lambda pol: pol.subs(val)
    a11, a12, c1, a21, a22, c2 = [sp(x) for x in (A11, A12, C1, A21, A22, C2)]
    Delta = a11 * a22 - a12 * a21
    Rat.Delta = Delta
    W = Rat(-(c1 * a22 - a12 * c2), 1)          # a11 w + a12 k = -c1 ; a21 w + a22 k = -c2
    K = Rat(-(a11 * c2 - a21 * c1), 1)
    r0 = {wv: W, kv: K}
    # D-derivatives: a11 Dw + a12 Dk = -rest1, a21 Dw + a22 Dk = -rest2
    dl1, dl2 = sp(DL1), sp(DL2)
    zeroD = {("Dw", ()): LP(), ("Dk", ()): LP()}
    assert (dl1.diffvar(("Dw", ())) - a11).iszero() and (dl1.diffvar(("Dk", ())) - a12).iszero()
    assert (dl2.diffvar(("Dw", ())) - a21).iszero() and (dl2.diffvar(("Dk", ())) - a22).iszero()
    rest1 = rat_subs(dl1.subs(zeroD), r0); rest2 = rat_subs(dl2.subs(zeroD), r0)
    DW = Rat(LP.const(-1), 1) * (rest1 * a22 - rest2 * a12)
    DK = Rat(LP.const(-1), 1) * (rest2 * a11 - rest1 * a21)
    r1 = {wv: W, kv: K, ("Dw", ()): DW, ("Dk", ()): DK}
    Za = rat_subs(sp(E13g), r1); Zb = rat_subs(sp(E12g), r1)
    return Za, Zb, Delta, W, K

def strip(num, Delta_factors_sing=None):
    return clear_neg(num)[0]

def newton(pol, sign=+1):
    """for each power of v: the extreme degree in m (max if sign=+1, min if -1)"""
    out = {}
    for mono in pol.d:
        d = dict(mono)
        i, j = d.get(vv, 0), d.get(mv, 0)
        out[i] = max(out.get(i, j), j) if sign > 0 else min(out.get(i, j), j)
    return [out.get(i) for i in range(max(out), -1, -1)]

if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    tmode = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    print("symbolic sizes: L1 %d, L2 %d, DL1 %d, DL2 %d, E13g %d, E12g %d terms" %
          tuple(len(x.d) for x in (L1, L2, DL1, DL2, E13g, E12g)))
    Za, Zb, Delta, W, K = relations(seed, tmode)
    print("Delta:", newton(clear_neg(Delta)[0]), "(degrees in m of the coefficients of v^i, i = top..0);", len(Delta.d), "terms")
    for nm, Z in (("Z_a", Za), ("Z_b", Zb)):
        num = clear_neg(Z.num)[0]
        print(nm, ": denominator Delta^%d, numerator %d terms, deg_v %d" % (Z.e, len(num.d), max(dict(mm).get(vv, 0) for mm in num.d)))
        print("    max deg_m per v^i (top..0):", newton(num, +1))
        print("    min deg_m per v^i (top..0):", newton(num, -1))
    ren = lambda var: var[0]
    with open("angleC_%d_%d.sing" % (seed, tmode), "w") as fh:
        fh.write("ring R = 0,(v,m),dp;\n")
        fh.write("poly Za = %s;\n" % to_singular(clear_neg(Za.num)[0], ren))
        fh.write("poly Zb = %s;\n" % to_singular(clear_neg(Zb.num)[0], ren))
        fh.write("poly Del = %s;\n" % to_singular(clear_neg(Delta)[0], ren))
        fh.write('"factors of Delta:"; factorize(Del);\n')
        fh.write('"gcd(Za,Del), gcd(Zb,Del), gcd(Za,Zb):"; gcd(Za,Del); gcd(Zb,Del); gcd(Za,Zb);\n')
        fh.write("quit;\n")
