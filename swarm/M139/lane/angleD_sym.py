"""Symbolic version of angleC.py: Z_a, Z_b with all planar jets symbolic (constant t or general t).
Writes angleC_sym.pkl.  Usage: python3 angleC_sym.py [tmode]   (1: constant t, 2: t(y,z))"""
import sys, pickle, time
import angleD as A
from angleD import *
tmode = int(sys.argv[1]) if len(sys.argv) > 1 else 1
t0 = time.time()
val = {}
if tmode == 1:
    allv = set()
    for pol in (A.L1, A.L2, A.DL1, A.DL2, A.E13g, A.E12g): allv |= pol.vars()
    val = {vr: LP() for vr in allv if vr[0] == "t" and vr[1] != (0, 0)}
sp = lambda pol: pol.subs(val) if val else pol
a11, a12, c1, a21, a22, c2 = [sp(x) for x in (A.A11, A.A12, A.C1, A.A21, A.A22, A.C2)]
Delta = a11 * a22 - a12 * a21
print("Delta =", Delta)
Rat.Delta = Delta
W = Rat(-(c1 * a22 - a12 * c2), 1); K = Rat(-(a11 * c2 - a21 * c1), 1)
r0 = {wv: W, kv: K}
dl1, dl2 = sp(A.DL1), sp(A.DL2)
zeroD = {("Dw", ()): LP(), ("Dk", ()): LP()}
rest1 = rat_subs(dl1.subs(zeroD), r0); rest2 = rat_subs(dl2.subs(zeroD), r0)
print("rest1, rest2:", len(rest1.num.d), len(rest2.num.d), "terms, powers", rest1.e, rest2.e, "t=%.1fs" % (time.time() - t0))
DW = Rat(LP.const(-1), 1) * (rest1 * a22 - rest2 * a12)
DK = Rat(LP.const(-1), 1) * (rest2 * a11 - rest1 * a21)
r1 = {wv: W, kv: K, ("Dw", ()): DW, ("Dk", ()): DK}
Za = rat_subs(sp(A.E13g), r1); print("Za:", len(Za.num.d), "terms, Delta^%d" % Za.e, "t=%.1fs" % (time.time() - t0))
Zb = rat_subs(sp(A.E12g), r1); print("Zb:", len(Zb.num.d), "terms, Delta^%d" % Zb.e, "t=%.1fs" % (time.time() - t0))
pickle.dump((Za.num, Za.e, Zb.num, Zb.e, Delta, W.num, K.num), open("angleD_sym_%d.pkl" % tmode, "wb"))
