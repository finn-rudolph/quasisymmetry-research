"""Branch S_* = 0 of Theorem D' (d_y c0 = -2 (p_z + c0 p_y)): Newton data at m -> infinity for the cubic strain curve
c = c0 + t E/m + c2/m^2 + c3/m^3 with arbitrary t(y,z) (angleD_sym_2.pkl).  Exact, symbolic.  Exploratory.
Usage: python3 poleS.py        (writes poleS.sing for factorization)"""
import pickle, sys, time
from lp import *
from angleC import p_, c_, t_, V, dpl
Za, ea, Zb, eb, Delta, Wn, Kn = pickle.load(open("angleD_sym_2.pkl", "rb"))
vv, mv = ("v", ()), ("m", ())
py, pz = p_(1, 0), p_(0, 1)
cache = {}
def rule(i, j):
    """c0^(i,j) on S = 0 in terms of c0^(0,*) and the jets of p"""
    if (i, j) in cache: return cache[(i, j)]
    if i == 0: r = c_(0, j)
    elif i == 1:
        r = -2 * (pz + c_(0, 0) * py)
        for _ in range(j): r = dpl(r, 1)
    else:
        r = dpl(rule(i - 1, j), 0)
        bad = [vr for vr in r.vars() if vr[0] == "c0" and vr[1][0] > 0]
        r = r.subs({vr: rule(*vr[1]) for vr in bad}) if bad else r
    cache[(i, j)] = r
    return r
def reduceS(pol):
    bad = [vr for vr in pol.vars() if vr[0] == "c0" and vr[1][0] > 0]
    return pol.subs({vr: rule(*vr[1]) for vr in bad}) if bad else pol
def layers(pol):
    out = {}
    for mono, c in pol.d.items():
        d = dict(mono); key = (d.get(vv, 0), d.get(mv, 0))
        out.setdefault(key, {})[tuple((x, e) for x, e in mono if x not in (vv, mv))] = c
    return out
def nm(var):
    n, idx = var
    return n + "".join(str(k) for k in idx)
res = {}
t0 = time.time()
fh = open("poleS.sing", "w")
allv = sorted(set(nm(x) for x in (Za.vars() | Zb.vars()) if x not in (vv, mv)))
fh.write("ring R = 0,(%s),dp;\n" % ",".join(allv))
for name, Z in (("Delta", Delta), ("Za", Za), ("Zb", Zb)):
    L = layers(Z)
    for i in sorted(set(k[0] for k in L), reverse=True):
        ds = sorted((k[1] for k in L if k[0] == i), reverse=True)
        for d in ds:
            r = reduceS(LP(L[(i, d)]))
            if not r.iszero():
                res[(name, i)] = (d, r)
                num, mins = clear_neg(r)
                print("%-5s v^%d: generic top m^%d, on S = 0 top m^%d, %d terms (cleared %s)  [%.0fs]" % (name, i, ds[0], d, len(r.d), {k[0] + str(k[1]): e for k, e in mins.items()}, time.time() - t0), flush=True)
                fh.write('poly %s%d = %s;\n"%s v^%d m^%d"; factorize(%s%d);\n' % (name, i, to_singular(num, nm), name, i, d, name, i))
                break
fh.write('"a1*b0 - a0*b1 (after clearing):"; poly RS = Za1*Zb0 - Za0*Zb1; size(RS); factorize(RS);\n')
fh.write("quit;\n"); fh.close()
pickle.dump(res, open("poleS.pkl", "wb"))

# ---- assertions used in Theorem D' (d) ----
E = V("E"); t = t_(0, 0); T = 1 + t * t
P = pz + c_(0, 0) * py
degb = [res[("Zb", i)][0] for i in (3, 2, 1, 0)]; dega = [res[("Za", i)][0] for i in (3, 2, 1, 0)]
ok = degb == [4, 4, 5, 5] and dega == [2, 3, 4, 4] and res[("Zb", 3)][1] == 16 * t * E**-3 * P**3 * T**3
ok &= res[("Delta", 0)][0] == 2 and res[("Delta", 0)][1] == 2 * T * E**-2 * P * P
print("cubic strain curve on S = 0: m-degrees [2,3,4,4] (Z_a), [4,4,5,5] (Z_b); coefficient of v^3 m^4 in Z_b = 16 t P^3 T^3 E^-3:", ok)
assert ok

# ---- closed forms used in the Addendum to Theorem C (branch sigma_t = 0, closed u-orbits) ----
N0 = lambda f: reduceS(dpl(f, 1) + c_(0, 0) * dpl(f, 0))        # N_t = d_z + c0 d_y on planar functions
NP, Nt = N0(P), N0(t)
a3 = res[("Za", 3)][1]; a1 = res[("Za", 1)][1]; b1 = res[("Zb", 1)][1]
okc = a3 == -16 * py * t * P**2 * T**3 * E**-1
okc &= a1 == -4 * (2 * NP - P * P) * T**2 * P**3 * E**-4
okc &= b1 == -4 * (P * Nt - t * (4 * NP - P * P)) * T**2 * P**3 * E**-5
print("on S = 0: coefficient of v^3 m^2 in Z_a = -16 p_y t P^2 T^3 / E, of v m^4 in Z_a = -4 (2 N_t(P) - P^2) T^2 P^3 / E^4,")
print("   of v m^5 in Z_b = -4 (P N_t(t) - t (4 N_t(P) - P^2)) T^2 P^3 / E^5:", okc)
assert okc
