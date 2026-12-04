"""Next two orders at a pole of order k >= 2 with c - g0 of order 1 (Proposition E, case j = 1):
        n = 1/m = s^k,   v = lam/s + v0 + O(s),   c = g0 + g1 s + g2 s^2 + O(s^3).
With eps = 1/k:  c_a^ = kappa_a(eps) g1 n^(eps-a) + kappa_a(2 eps) g2 n^(2 eps - a) + ...  (a = 1,2,3),
                 c_0^ = g0 + kappa_0(eps) g1 s + O(s^2).
A monomial has exponent omega = a - (b - d) eps (Proposition E); k * omega = k a - b + d =: W.  With W* the maximum,
        Z s^(W*) = L + s A + s^2 B + O(s^3)       (v = lam/s + v0 + v1 s,  c up to g3 s^3),
        A = d/ds [TOP at the series]_(s=0) + [monomials with W = W* - 1 at the leading values],  B: the next coefficient.
This script computes L (again) and A exactly, for Z_a and Z_b, and reduces A on the double root sigma_* = 0 of L,
i.e. on  d_y g0 = (2/k) lam g1 - 2 (p_z + g0 p_y)  (an identity in (y,z): its derivatives are used too; lam = lam(y,z)).
Usage: python3 poleN.py [k]   (default 2);  python3 poleN.py k num  adds an exact rational test of L + s A.
Writes poleN_<k>.sing (factorizations of the reduced A_a, A_b)."""
import pickle, sys, random
from fractions import Fraction as Fr
from math import comb
from lp import *
from angleC import p_, c_, t_, V
k = int(sys.argv[1]) if len(sys.argv) > 1 else 2
Za, ea, Zb, eb, Delta, Wn, Kn = pickle.load(open("angleD_sym_2.pkl", "rb"))
vv, mv = ("v", ()), ("m", ())
E, sv, v0, v1 = V("E"), V("s"), V("v0"), V("v1")
def g0_(i, j): return V("g0", (i, j))
def g1_(i, j): return V("g1", (i, j))
def g2_(i, j): return V("g2", (i, j))
def g3_(i, j): return V("g3", (i, j))
def lam_(i, j): return V("lam", (i, j))
lam = lam_(0, 0)
PL = ("p", "g0", "g1", "g2", "g3", "lam")
def dpl(pol, which):
    r = LP()
    for var in pol.vars():
        name, idx = var
        if name in PL:
            j = list(idx); j[which] += 1
            r = r + pol.diffvar(var) * V(name, tuple(j))
        elif name == "E":
            r = r - pol.diffvar(var) * E * (p_(1, 0) if which == 0 else p_(0, 1))
    return r
def jet(expr, i, j):
    for _ in range(i): expr = dpl(expr, 0)
    for _ in range(j): expr = dpl(expr, 1)
    return expr

def kappa(rho):
    binom = [Fr(1), rho, rho * (rho - 1) / 2, rho * (rho - 1) * (rho - 2) / 6]
    return [sum(binom[b] * comb(b, a) * (-1) ** (b - a) for b in range(a, 4)) for a in range(4)]
eps = Fr(1, k)
k1, k2, k3 = kappa(eps), kappa(2 * eps), kappa(3 * eps)

def Wt(mono):
    w = 0
    for (name, idx), e in mono:
        if name == "m": w += k * e
        elif name == "v": w += e
        elif name == "t": w += (k - 1) * e
        elif name == "c2": w += (2 * k - 1) * e
        elif name == "c3": w += (3 * k - 1) * e
    return w

def series_rules(pol):
    """symbol -> leading + s * first correction"""
    rules = {vv: lam + sv * v0 + sv * sv * v1, mv: LP.const(1)}
    s2 = sv * sv
    for var in pol.vars():
        name, idx = var
        if name == "t": rules[var] = k1[1] * jet(g1_(0, 0) * E**-1, *idx) + sv * k2[1] * jet(g2_(0, 0) * E**-1, *idx) + s2 * k3[1] * jet(g3_(0, 0) * E**-1, *idx)
        elif name == "c2": rules[var] = k1[2] * g1_(*idx) + sv * k2[2] * g2_(*idx) + s2 * k3[2] * g3_(*idx)
        elif name == "c3": rules[var] = k1[3] * g1_(*idx) + sv * k2[3] * g2_(*idx) + s2 * k3[3] * g3_(*idx)
        elif name == "c0": rules[var] = g0_(*idx) + sv * k1[0] * g1_(*idx) + s2 * k2[0] * g2_(*idx)
    return rules

def coeff_s(pol, e):
    out = {}
    for mono, cf in pol.d.items():
        d = dict(mono)
        if d.get(("s", ()), 0) == e:
            d.pop(("s", ()), None)
            out[tuple(sorted(d.items()))] = cf
    return LP(out)

def expand(Z):
    ws = {}
    for mono in Z.d: ws.setdefault(Wt(mono), []).append(mono)
    Wstar = max(ws)
    top = LP({mono: Z.d[mono] for mono in ws[Wstar]})
    sub = LP({mono: Z.d[mono] for mono in ws.get(Wstar - 1, [])})
    sub2 = LP({mono: Z.d[mono] for mono in ws.get(Wstar - 2, [])})
    ts = top.subs(series_rules(top)); ss = sub.subs(series_rules(sub)); s2s = sub2.subs(series_rules(sub2))
    L = coeff_s(ts, 0)
    A = coeff_s(ts, 1) + coeff_s(ss, 0)
    B2 = coeff_s(ts, 2) + coeff_s(ss, 1) + coeff_s(s2s, 0)
    return Wstar, L, A, B2, len(top.d), len(sub.d), len(sub2.d)

# reduction on sigma_* = 0:  g0^(1,0) = (2/k) lam g1 - 2 (p_z + g0 p_y)
R = Fr(2, k) * lam * g1_(0, 0) - 2 * (p_(0, 1) + g0_(0, 0) * p_(1, 0))
def reduce_sigma(pol):
    while True:
        bad = [var for var in pol.vars() if var[0] == "g0" and var[1][0] >= 1]
        if not bad: return pol
        pol = pol.subs({var: jet(R, var[1][0] - 1, var[1][1]) for var in bad})

g0, g1 = g0_(0, 0), g1_(0, 0)
P = p_(0, 1) + g0 * p_(1, 0)
S = g0_(1, 0) + 2 * P
res = {}
for name, Z in (("Za", Za), ("Zb", Zb)):
    Wstar, L, A, B2, nt, ns, ns2 = expand(Z)
    res[name] = (Wstar, L, A, B2)
    print("%s: W* = %d (exponent %d/%d), %d / %d / %d monomials of weight W*, W*-1, W*-2; L %d terms, A %d terms, B %d terms" % (name, Wstar, Wstar, k, nt, ns, ns2, len(L.d), len(A.d), len(B2.d)))
th = eps
okL = res["Za"][1] == -4 * th**3 * g1**3 * P**3 * S * (S - 2 * th * lam * g1)**2 * E**-8
okL &= res["Zb"][1] == 2 * th**4 * g1**4 * P**3 * (5 * S + th * (3 * th - 1) * lam * g1) * (S - 2 * th * lam * g1)**2 * E**-10
print("leading coefficients L equal those of Proposition E (theta = 1/%d):" % k, okL)
assert okL
red = {}
for name in ("Za", "Zb"):
    Lr = reduce_sigma(res[name][1]); Ar = reduce_sigma(res[name][2])
    assert Lr.iszero()
    print("%s on sigma_* = 0: L = 0;  A has %d terms" % (name, len(Ar.d)))
    Ar = reduce_sigma(res[name][3])
    red[name] = Ar
    degv0 = max((dict(mm).get(("v0", ()), 0) for mm in Ar.d), default=None)
    degv1 = max((dict(mm).get(("v1", ()), 0) for mm in Ar.d), default=None)
    names = sorted(set((vr[0], vr[1]) for vr in Ar.vars()))
    print("%s on sigma_* = 0: B has %d terms, degree in v0: %s, in v1: %s" % (name, len(Ar.d), degv0, degv1))
    print("     symbols:", " ".join("%s%s" % (n_, "".join(str(i) for i in ix)) for n_, ix in names))
# ---- closed forms of the reduced second-order coefficients (asserted for k = 2, 3) ----
if k == 2:
    X = g1 * (v0 - 2 * p_(1, 0)) + 2 * g2_(0, 0) * lam - g1_(1, 0)
    N0lam = lam_(0, 1) + g0 * lam_(1, 0)                                   # N_0 = d_z + g0 d_y  (N on the pole locus)
    N0P = reduce_sigma(dpl(P, 1) + g0 * dpl(P, 0))                         # N_0(P) on sigma_* = 0
    okB = red["Za"] == Fr(-1, 4) * lam * g1**4 * P**3 * (2 * X * X - 4 * E * E * lam * lam - P * P) * E**-8
    okB &= red["Zb"] == Fr(1, 32) * g1**5 * P**3 * (21 * lam * X * X + 4 * (P * N0lam - lam * N0P - lam * P * P)) * E**-10
    print("k = 2, on sigma_* = 0:  B_a = -(1/4) lam g1^4 P^3 (2 X^2 - 4 E^2 lam^2 - P^2)/E^8,")
    print("   B_b = (1/32) g1^5 P^3 (21 lam X^2 + 4 (P N0(lam) - lam N0(P) - lam P^2))/E^10,  X = g1 (v0 - 2 p_y) + 2 g2 lam - d_y g1 :", okB)
    assert okB
if k == 3:
    X3 = 2 * g1 * (v0 - 3 * p_(1, 0)) + 4 * g2_(0, 0) * lam - 3 * g1_(1, 0)
    okB = red["Za"] == Fr(-8, 729) * lam * g1**4 * P**3 * X3 * X3 * E**-8
    okB &= red["Zb"] == Fr(20, 2187) * lam * g1**5 * P**3 * X3 * X3 * E**-10
    print("k = 3, on sigma_* = 0:  B_a = -(8/729) lam g1^4 P^3 X^2/E^8,  B_b = (20/2187) lam g1^5 P^3 X^2/E^10,")
    print("   X = 2 g1 (v0 - 3 p_y) + 4 g2 lam - 3 d_y g1 :", okB)
    assert okB
def nm(var): return var[0] + "".join(str(i) for i in var[1])
allv = sorted(set(nm(x) for nme in red for x in red[nme].vars()))
with open("poleN_%d.sing" % k, "w") as fh:
    fh.write("ring R = 0,(%s),dp;\n" % ",".join(allv))
    for nme in ("Za", "Zb"):
        num, cl = clear_neg(red[nme])
        fh.write("poly %s = %s;\n" % (nme, to_singular(num, nm)))
        fh.write('"%s (cleared %s):"; factorize(%s);\n' % (nme, str({a[0]: e for a, e in cl.items()}).replace('"', ''), nme))
    fh.write("quit;\n")
pickle.dump((res, red), open("poleN_%d.pkl" % k, "wb"))

if len(sys.argv) > 2 and sys.argv[2] == "num":
    def evalLP(pol, val, cache):
        tot = Fr(0)
        for mono, cf in pol.d.items():
            t = cf
            for var, e in mono:
                key = (var, e)
                x = cache.get(key)
                if x is None:
                    x = val[var] ** e; cache[key] = x
                t = t * x
            tot += t
        return tot
    allz = Za.vars() | Zb.vars()
    orders = sorted(set(idx for (name, idx) in allz if name in ("t", "c2", "c3", "c0", "p")))
    random.seed(11)
    rnd = lambda: Fr(random.choice([-1, 1]) * random.randint(1, 9), random.randint(1, 7))
    base = {("E", ()): abs(rnd()), ("v0", ()): rnd(), ("v1", ()): rnd()}
    for idx in orders:
        for nme in ("p", "g0", "g1", "g2", "g3", "lam"): base[(nme, idx)] = rnd()
    tj1 = {idx: evalLP(jet(g1_(0, 0) * E**-1, *idx), base, {}) for idx in orders}
    tj2 = {idx: evalLP(jet(g2_(0, 0) * E**-1, *idx), base, {}) for idx in orders}
    tj3 = {idx: evalLP(jet(g3_(0, 0) * E**-1, *idx), base, {}) for idx in orders}
    Bv = {nme: evalLP(res[nme][3], base, {}) for nme in res}
    Lv = {nme: evalLP(res[nme][1], base, {}) for nme in res}
    Av = {nme: evalLP(res[nme][2], base, {}) for nme in res}
    okn = True
    for nme, Z in (("Za", Za), ("Zb", Zb)):
        Wstar = res[nme][0]
        errs = []
        for s_ in (Fr(1, 10**4), Fr(1, 10**8)):
            n = s_**k
            val = dict(base)
            val[mv] = 1 / n; val[vv] = base[("lam", (0, 0))] / s_ + base[("v0", ())] + base[("v1", ())] * s_
            for idx in orders:
                # exact jets of the re-expanded cubic for c = g0 + g1 s + g2 s^2 (n^(1/k) = s)
                val[("c0", idx)] = base[("g0", idx)] + k1[0] * s_ * base[("g1", idx)] + k2[0] * s_**2 * base[("g2", idx)] + k3[0] * s_**3 * base[("g3", idx)]
                val[("t", idx)] = (k1[1] * s_ * tj1[idx] + k2[1] * s_**2 * tj2[idx] + k3[1] * s_**3 * tj3[idx]) / n
                val[("c2", idx)] = (k1[2] * s_ * base[("g1", idx)] + k2[2] * s_**2 * base[("g2", idx)] + k3[2] * s_**3 * base[("g3", idx)]) / n**2
                val[("c3", idx)] = (k1[3] * s_ * base[("g1", idx)] + k2[3] * s_**2 * base[("g2", idx)] + k3[3] * s_**3 * base[("g3", idx)]) / n**3
            zs = evalLP(Z, val, {}) * s_**Wstar
            errs.append(float((zs - Lv[nme] - s_ * Av[nme]) / s_**2 / Bv[nme] - 1))
        print("%s: ((Z s^W* - L - s A)/s^2) / B - 1 at s = 1e-4, 1e-8:  %.3e  %.3e" % (nme, errs[0], errs[1]))
        okn &= abs(errs[1]) < 1e-5 and abs(errs[1]) < abs(errs[0]) / 100
    assert okn
    print("exact rational evaluation agrees with L + s A + s^2 B (k = %d)" % k)
