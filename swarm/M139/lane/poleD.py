"""Branches t_* = +-i (1 + t^2 = 0) and t_* = 0 of Theorem D': Newton data at m -> infinity for the cubic strain curve
c = c0 + t E/m + c2/m^2 + c3/m^3 (angleD_sym_2.pkl, from  python3 angleD_sym.py 2), with all derivatives of t set to
zero (t constant) and then t^2 = -1, resp. t = 0.  Exact, symbolic in all planar jets.
Usage: python3 poleD.py         (writes poleD.sing for factorization)"""
import pickle, sys, os
from lp import *
from angleC import p_, c_, t_, V
Za, ea, Zb, eb, Delta, Wn, Kn = pickle.load(open("angleD_sym_2.pkl", "rb"))
tv, vv, mv = ("t", (0, 0)), ("v", ()), ("m", ())
def const_t(pol):
    """set the derivatives of t to zero"""
    return LP({mono: c for mono, c in pol.d.items() if not any(x[0] == "t" and x != tv for x, e in mono)})
Za, Zb, Delta = const_t(Za), const_t(Zb), const_t(Delta)
if os.path.exists("angleD_sym_1.pkl"):          # cross-check with the separate run for constant t
    Za1, _, Zb1, _, Delta1, _, _ = pickle.load(open("angleD_sym_1.pkl", "rb"))
    assert Za == Za1 and Zb == Zb1 and Delta == Delta1
    print("agrees with the separate symbolic run for constant t (angleD_sym_1.pkl)")

def red_i(pol):
    """reduce with t^2 = -1"""
    acc = {}
    for mono, c in pol.d.items():
        d = dict(mono); e = d.pop(tv, 0)
        if (e // 2) % 2: c = -c
        if e % 2: d[tv] = 1
        key = tuple(sorted(d.items()))
        acc[key] = acc.get(key, 0) + c
    return LP({k: c for k, c in acc.items() if c != 0})
def red_0(pol):
    return LP({mono: c for mono, c in pol.d.items() if tv not in dict(mono)})

def tops(pol):
    """for each power of v: top degree in m and its coefficient"""
    top = {}
    for mono in pol.d:
        d = dict(mono); i, j = d.get(vv, 0), d.get(mv, 0)
        if i not in top or j > top[i]: top[i] = j
    out = {i: {} for i in top}
    for mono, c in pol.d.items():
        d = dict(mono); i, j = d.get(vv, 0), d.get(mv, 0)
        if j == top[i]:
            out[i][tuple((x, e) for x, e in mono if x not in (vv, mv))] = c
    return top, {i: LP(o) for i, o in out.items()}

def nm(var):
    n, idx = var
    if var == tv: return "t"          # the parameter of the Singular ring (Singular would read t00 as t^0)
    return n + "".join(str(k) for k in idx)
fh = open("poleD.sing", "w")
allv = sorted(set(nm(x) for x in (Za.vars() | Zb.vars()) if x not in (vv, mv, tv)))
fh.write("ring R = (0,t),(%s),dp; minpoly = t2+1;\n" % ",".join(allv))
for label, red in (("I", red_i), ("IV", red_0)):
    print("branch", label, "(t = i)" if label == "I" else "(t = 0)")
    for name, Z in (("Delta", Delta), ("Za", Za), ("Zb", Zb)):
        top, co = tops(red(Z))
        print("   %-5s top m-degrees for v^3..v^0:" % name, [top.get(i) for i in (3, 2, 1, 0)] if name != "Delta" else [top.get(0)],
              "; terms of the top coefficients:", [len(co[i].d) for i in sorted(co, reverse=True)])
        for i in sorted(co, reverse=True):
            num, mins = clear_neg(co[i])
            fh.write('"%s %s v^%d m^%d, cleared %s"; factorize(%s);\n' % (label, name, i, top[i], str(mins).replace('"', ''), to_singular(num, nm)))
fh.write("quit;\n"); fh.close()

# ---- assertions used in Theorem D' (b): branch 1 + t^2 = 0 ----
t = LP.var(tv); E = V("E"); py, pz = p_(1, 0), p_(0, 1)
P = pz + c_(0, 0) * py
S = c_(1, 0) + 2 * P
c2 = V("c2", (0, 0))
topD, coD = tops(red_i(Delta))
topb, cob = tops(red_i(Zb))
ok = (topD[0] == 1 and coD[0] == red_i(8 * t * c2 * P * P * E**-3))
ok &= [topb[i] for i in (3, 2, 1, 0)] == [1, 3, 4, 6]
ok &= cob[0] == red_i(-16 * t * c2 * P**3 * S**3 * E**-7)
print("branch 1 + t^2 = 0: Delta = 8 t c2 P^2 E^-3 m + ..., Z_b has m-degrees [1,3,4,6] in v^3..v^0 and the")
print("   coefficient of v^0 m^6 is -16 t c2 P^3 S^3 E^-7:", ok)
# branch t = 0: nothing new is needed (the generic top coefficients of checkD.py at t = 0); cross-check
topa0, coa0 = tops(red_0(Za)); topb0, cob0 = tops(red_0(Zb))
ok0 = [topa0[i] for i in (3, 2, 1, 0)] == [1, 3, 5, 5] and [topb0[i] for i in (3, 2, 1, 0)] == [3, 5, 5, 7]
ok0 &= coa0[1] == 16 * S * S * P**3 * E**-4 and cob0[0] == 6 * P**3 * S**3 * E**-6
print("t = 0: degrees [1,3,5,5], [3,5,5,7]; coefficient of v m^5 in Z_a = 16 S^2 P^3 E^-4, of m^7 in Z_b = 6 P^3 S^3 E^-6:", ok0)
assert ok and ok0
