"""Poles of order k >= 2 of m = |grad psi|^2 on a complexified u-orbit, c regular: c = g0 + g1 s + ..., s = n^(1/k), n = 1/m.
Leading terms of Z_a, Z_b (cubic relations Z^(3) of angleD_sym_2.pkl evaluated at the re-expanded Taylor jets
c_a^ = kappa_a g1 n^(1/k - a) + ..., a = 1,2,3, c_0^ = g0 + ...) along v = lam / s.
Weights (times k):  m: k,  v: 1,  jets of c1 = t E: k-1,  of c2: 2k-1,  of c3: 3k-1,  jets of c0, p, E: 0.
Usage: python3 poleK.py [k [j]]      (default k = 2, j = 1; writes poleK_<k>[_<j>].sing).
With j > 1: c = g0 + g_j s^j + ... (c - g0 vanishes to order j at the pole), weights of c_a: a - j/k."""
import pickle, sys
from fractions import Fraction as Fr
from lp import *
from angleC import p_, c_, t_, V, dpl
k = int(sys.argv[1]) if len(sys.argv) > 1 else 2
jj = int(sys.argv[2]) if len(sys.argv) > 2 else 1          # c = g0 + g_j s^j + ..., 1 <= j < k
assert 1 <= jj < k
Za, ea, Zb, eb, Delta, Wn, Kn = pickle.load(open("angleD_sym_2.pkl", "rb"))
vv, mv = ("v", ()), ("m", ())
def weight(mono):
    w = 0
    for (name, idx), e in mono:
        if name == "m": w += k * e
        elif name == "v": w += e
        elif name == "t": w += (k - jj) * e
        elif name == "c2": w += (2 * k - jj) * e
        elif name == "c3": w += (3 * k - jj) * e
    return w
def toppart(pol):
    wmax = max(weight(mono) for mono in pol.d)
    return wmax, LP({mono: c for mono, c in pol.d.items() if weight(mono) == wmax})
# kappa_a: coefficient of N^a in the cubic Taylor polynomial of N^theta at n, divided by n^(theta - a)
th = Fr(jj, k)
binom = [Fr(1), th, th * (th - 1) / 2, th * (th - 1) * (th - 2) / 6]
from math import comb
kap = [sum(binom[b] * comb(b, a) * (-1) ** (b - a) for b in range(a, 4)) for a in range(4)]
print("k =", k, "j =", jj, " kappa_0..3 =", [str(x) for x in kap])
lam, E = V("lam"), V("E")
def g_(i, j): return V("g", (i, j))
PLg = ("p", "g")
def dplg(pol, which):
    r = LP()
    for var in pol.vars():
        name, idx = var
        if name in PLg:
            j = list(idx); j[which] += 1
            r = r + pol.diffvar(var) * V(name, tuple(j))
        elif name == "E":
            r = r - pol.diffvar(var) * E * (p_(1, 0) if which == 0 else p_(0, 1))
    return r
def jet(expr, i, j):
    for _ in range(i): expr = dplg(expr, 0)
    for _ in range(j): expr = dplg(expr, 1)
    return expr
def lead(pol):
    """substitute v = lam, m = 1, c1 = kappa_1 g1 (i.e. t = kappa_1 g1 / E), c2 = kappa_2 g1, c3 = kappa_3 g1 (jet-wise)"""
    rules = {vv: lam, mv: LP.const(1)}
    for var in pol.vars():
        name, idx = var
        if name == "t": rules[var] = jet(kap[1] * g_(0, 0) * E**-1, *idx)
        elif name == "c2": rules[var] = kap[2] * g_(*idx)
        elif name == "c3": rules[var] = kap[3] * g_(*idx)
    return pol.subs(rules)
def nm(var):
    return var[0] + "".join(str(i) for i in var[1])
out = {}
for name, Z in (("Delta", Delta), ("Za", Za), ("Zb", Zb)):
    w, top = toppart(Z)
    L = lead(top)
    out[name] = L
    deg = max((dict(mm).get(("lam", ()), 0) for mm in L.d), default=None)
    print("%-5s top weight %d/%d, %d terms in the top part; leading polynomial: %d terms, degree in lam: %s" % (name, w, k, len(top.d), len(L.d), deg))
allv = sorted(set(nm(x) for nme in out for x in out[nme].vars()) - {"lam"})
tag = "%d" % k if jj == 1 else "%d_%d" % (k, jj)
with open("poleK_%s.sing" % tag, "w") as fh:
    fh.write("ring R = 0,(lam,%s),dp;\n" % ",".join(allv))
    for nme in ("Delta", "Za", "Zb"):
        num, cl = clear_neg(out[nme])
        fh.write("poly %s = %s;\n" % (nme, to_singular(num, nm)))
        fh.write('"%s (cleared %s):"; factorize(%s);\n' % (nme, str({a[0]: e for a, e in cl.items()}).replace('"', ''), nme))
    fh.write('"resultant in lam:"; poly R0 = resultant(Za, Zb, lam); size(R0); factorize(R0);\nquit;\n')
pickle.dump(out, open("poleK_%s.pkl" % tag, "wb"))

# ---- closed forms (asserted for k = 2, 3) ----
g = g_(0, 0); py, pz = p_(1, 0), p_(0, 1)
P = pz + c_(0, 0) * py
S = c_(1, 0) + 2 * P
if k == 2 and jj == 1:
    ok = out["Delta"] == Fr(1, 2) * g**2 * P**2 * E**-4
    ok &= out["Za"] == Fr(-1, 2) * S * (S - lam * g)**2 * g**3 * P**3 * E**-8
    ok &= out["Zb"] == Fr(1, 32) * (lam * g + 20 * S) * (S - lam * g)**2 * g**4 * P**3 * E**-10
    print("k = 2: leading parts  Delta = g1^2 P^2/(2E^4) m^3,  Z_a = -S (S - lam g1)^2 g1^3 P^3/(2E^8) m^(15/2),")
    print("       Z_b = (lam g1 + 20 S)(S - lam g1)^2 g1^4 P^3/(32 E^10) m^9 :", ok)
    assert ok
if k == 3 and jj == 1:
    ok = out["Delta"] == Fr(2, 9) * g**2 * P**2 * E**-4
    ok &= out["Za"] == Fr(-4, 243) * S * (3 * S - 2 * lam * g)**2 * g**3 * P**3 * E**-8
    ok &= out["Zb"] == Fr(10, 729) * S * (3 * S - 2 * lam * g)**2 * g**4 * P**3 * E**-10
    print("k = 3: leading parts  Delta = 2 g1^2 P^2/(9E^4) m^(10/3),  Z_a = -4 S (3S - 2 lam g1)^2 g1^3 P^3/(243 E^8) m^8,")
    print("       Z_b = 10 S (3S - 2 lam g1)^2 g1^4 P^3/(729 E^10) m^(29/3) :", ok)
    assert ok
if k == 4 and jj == 1:
    ok = out["Delta"] == Fr(1, 8) * g**2 * P**2 * E**-4
    ok &= out["Za"] == Fr(-1, 64) * S * (2 * S - lam * g)**2 * g**3 * P**3 * E**-8
    ok &= out["Zb"] == Fr(1, 8192) * (80 * S - lam * g) * (2 * S - lam * g)**2 * g**4 * P**3 * E**-10
    print("k = 4: leading parts  Delta = g1^2 P^2/(8E^4) m^(7/2),  Z_a = -S (2S - lam g1)^2 g1^3 P^3/(64 E^8) m^(33/4),")
    print("       Z_b = (80 S - lam g1)(2S - lam g1)^2 g1^4 P^3/(8192 E^10) m^10 :", ok)
    assert ok
