"""Independent pointwise check of the elimination behind Theorem C (angleC_sym_2.pkl) and Theorem D (angleD_sym_2.pkl).
At random rational values of ALL symbols (planar jets, E, m, v):
  solve L1 = L2 = 0 for (w, k)   [2x2 linear system over Q],
  solve D(L1) = D(L2) = 0 for (Dw, Dk)   [2x2 linear system over Q],
  insert in (E13g), (E12g) and compare with the stored  Z_a/Delta^e, Z_b/Delta^e,  W/Delta, K/Delta.
This does not use the classes Rat / rat_subs with which the stored relations were computed.
Usage: python3 pointCD.py [number of points, default 6]"""
import sys, random, pickle
from fractions import Fraction as Fr
from lp import *

npts = int(sys.argv[1]) if len(sys.argv) > 1 else 6
def ev(pol, val):
    tot = Fr(0)
    for mono, cf in pol.d.items():
        term = cf
        for vr, e in mono:
            term *= val[vr] ** e
        tot += term
    return tot
def lin2(pol, val, a, b):
    """pol = A*a + B*b + C at the point val (a, b symbols not in val)"""
    A = ev(pol.diffvar(a), val); B = ev(pol.diffvar(b), val)
    C = ev(pol.subs({a: LP(), b: LP()}), val)
    return A, B, C
def solve(A1, B1, C1, A2, B2, C2):
    det = A1 * B2 - B1 * A2
    assert det != 0
    return (-C1 * B2 + B1 * C2) / det, (-A1 * C2 + A2 * C1) / det, det
wv, kv, Dwv, Dkv = ("w", ()), ("k", ()), ("Dw", ()), ("Dk", ())
ok = True
for modname, pkl in (("angleC", "angleC_sym_2.pkl"), ("angleD", "angleD_sym_2.pkl")):
    M = __import__(modname)
    Za, ea, Zb, eb, Delta, Wn, Kn = pickle.load(open(pkl, "rb"))
    allv = set()
    for pol in (M.L1, M.L2, M.DL1, M.DL2, M.E13g, M.E12g): allv |= pol.vars()
    free = sorted(vr for vr in allv if vr not in (wv, kv, Dwv, Dkv))
    rng = random.Random(2026)
    good = 0
    for _ in range(npts):
        val = {}
        for vr in free:
            x = Fr(rng.randint(-9, 9), rng.randint(1, 7))
            if x == 0: x = Fr(2, 3)
            if vr[0] in ("E", "m"): x = abs(x)
            val[vr] = x
        w, k, det = solve(*lin2(M.L1, val, wv, kv), *lin2(M.L2, val, wv, kv))
        val[wv], val[kv] = w, k
        Dw, Dk, det2 = solve(*lin2(M.DL1, val, Dwv, Dkv), *lin2(M.DL2, val, Dwv, Dkv))
        val[Dwv], val[Dkv] = Dw, Dk
        d = ev(Delta, val)
        res = [det == d, det2 == d, w == ev(Wn, val) / d, k == ev(Kn, val) / d,
               ev(M.E13g, val) == ev(Za, val) / d**ea, ev(M.E12g, val) == ev(Zb, val) / d**eb]
        good += all(res)
    print("%s: %d/%d random rational points: Delta, w, k, Z_a/Delta^%d, Z_b/Delta^%d agree with the pointwise elimination" % (modname, good, npts, ea, eb))
    ok &= (good == npts)
assert ok
print("pointwise check of the eliminations of Theorems C and D passed")
