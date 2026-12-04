"""Poles of ANY order k >= 2 of m = |grad psi|^2 on a complexified u-orbit, c regular there:
        n = 1/m = s^k,   c = g0 + g s^j + O(s^(j+1))  (1 <= j <= k-1, g != 0),   v = lam / s + O(1).
Put theta = j/k, eps = 1/k.  The cubic relations Z^(3) of angleD_sym_2.pkl are evaluated at the re-expanded Taylor jets
        c_a^ = kappa_a(theta) g n^(theta - a) (1 + O(s)), a = 1,2,3,     c_0^ = g0 + O(n^theta),
kappa_a(theta) = sum_{b=a..3} binom(theta,b) C(b,a) (-1)^(b-a)   (polynomials in theta; theta is kept SYMBOLIC here).
A monomial with  a = deg_m + #(c1-jets) + 2 #(c2-jets) + 3 #(c3-jets),  b = #(c1-, c2-, c3-jets),  d = deg_v
is  n^-(a - b theta + d eps) (leading value + O(s)).  Part 1 checks, for Delta, Z_a, Z_b, that with a* = max a and
q* = max (a - b + d) the set TOP = {a = a*, a - b + d = q*} is not empty.  Then for 0 < eps <= theta < 1
        a - b theta + d eps <= a - (b - d) theta = (1 - theta) a + theta (a - b + d) <= a* - b* theta,   b* = a* - q*,
with equality iff the monomial is in TOP and (d = 0 or eps = theta).  Hence the leading coefficient is
        L(lam, theta)   for j = 1 (theta = eps = 1/k),          L(0, theta)   for 2 <= j <= k-1 (theta = j/k),
where L is the sum over TOP with v -> lam, m -> 1, c_a-jets -> jets of kappa_a(theta) g.  Part 2 asserts the closed forms
of L.  Part 3 (python3 poleTh.py num): exact rational evaluation of the full Z_a, Z_b, Delta on c = g0 + g s^j, n = s^k,
v = lam/s + v0 at small rational s: Z n^(a* - b* theta) -> L  (independent test of the bookkeeping of Parts 1, 2).

Part 4 (case j >= k:  c = g0 + c1 n + O(n^(1+eps)),  c1 = t_* E finite).  Then c_1^ = c1 + O(n^eps), c_2^ = O(n^(eps-1)),
c_3^ = O(n^(eps-2)), so a monomial is O(n^-omega) with
        omega <= a_m + (1-eps) b_2 + (2-eps) b_3 + eps d = (a - b + d) - eps (b_2 + b_3) - (1 - eps) d <= q* = a* - b*,
with equality iff a - b + d = q*, d = 0, b_2 = b_3 = 0, i.e. the monomial is m^(q*) times jets of p, c0, t only.
Part 4 asserts the sum L0 of these monomials in closed form; "num" tests it on c = g0 + c1 n + g n^(1 + j'/k).
"""
import pickle, sys, random
from fractions import Fraction as Fr
from math import comb
from lp import *
from angleC import p_, c_, t_, V, dpl
Za, ea, Zb, eb, Delta, Wn, Kn = pickle.load(open("angleD_sym_2.pkl", "rb"))
vv, mv = ("v", ()), ("m", ())
th, lam, E = V("th"), V("lam"), V("E")
def g_(i, j): return V("g", (i, j))

def abd(mono):
    a = b = d = 0
    for (name, idx), e in mono:
        if name == "m": a += e
        elif name == "v": d += e
        elif name == "t": a += e; b += e
        elif name == "c2": a += 2 * e; b += e
        elif name == "c3": a += 3 * e; b += e
    return a, b, d

def toppart(pol):
    data = [(abd(mono), mono) for mono in pol.d]
    astar = max(x[0][0] for x in data)
    qstar = max(x[0][0] - x[0][1] + x[0][2] for x in data)
    top = LP({mono: pol.d[mono] for (a, b, d), mono in data if a == astar and a - b + d == qstar})
    assert len(top.d) > 0
    return astar, astar - qstar, top

binom = [LP.const(1), th, th * (th - 1) * Fr(1, 2), th * (th - 1) * (th - 2) * Fr(1, 6)]
kap = [LP()] * 4
for a_ in range(4):
    acc = LP()
    for b_ in range(a_, 4): acc = acc + binom[b_] * (comb(b_, a_) * (-1) ** (b_ - a_))
    kap[a_] = acc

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
    rules = {vv: lam, mv: LP.const(1)}
    for var in pol.vars():
        name, idx = var
        if name == "t": rules[var] = kap[1] * jet(g_(0, 0) * E**-1, *idx)
        elif name == "c2": rules[var] = kap[2] * g_(*idx)
        elif name == "c3": rules[var] = kap[3] * g_(*idx)
    return pol.subs(rules)

out, wts = {}, {}
for name, Z in (("Delta", Delta), ("Za", Za), ("Zb", Zb)):
    astar, bstar, top = toppart(Z)
    L = lead(top)
    out[name], wts[name] = L, (astar, bstar)
    print("%-5s leading exponent of m: %d - %d theta; TOP has %d monomials; L has %d terms" % (name, astar, bstar, len(top.d), len(L.d)))

g = g_(0, 0); py, pz = p_(1, 0), p_(0, 1)
P = pz + c_(0, 0) * py
S = c_(1, 0) + 2 * P
s1 = S - 2 * th * lam * g                       # = (D c + 2 P_1) at the pole when j = 1 (D s = -(2/k) lam there)
ok = wts == {"Delta": (4, 2), "Za": (9, 3), "Zb": (11, 4)}
ok &= out["Delta"] == 2 * th**2 * g**2 * P**2 * E**-4
ok &= out["Za"] == -4 * th**3 * g**3 * P**3 * S * s1**2 * E**-8
ok &= out["Zb"] == 2 * th**4 * g**4 * P**3 * (5 * S + th * (3 * th - 1) * lam * g) * s1**2 * E**-10
print("closed forms, theta symbolic:  Delta ~ 2 th^2 g^2 P^2 / E^4 m^(4 - 2 th),")
print("   Z_a ~ -4 th^3 g^3 P^3 S (S - 2 th lam g)^2 / E^8 m^(9 - 3 th),")
print("   Z_b ~ 2 th^4 g^4 P^3 (5 S + th (3 th - 1) lam g)(S - 2 th lam g)^2 / E^10 m^(11 - 4 th) :", ok)
assert ok
pickle.dump((out, wts), open("poleTh.pkl", "wb"))

# ---- Part 4: j >= k ----
def counts(mono):
    am = d = b23 = 0
    for (name, idx), e in mono:
        if name == "m": am += e
        elif name == "v": d += e
        elif name in ("c2", "c3"): b23 += e
    return am, d, b23
t0 = t_(0, 0); T = 1 + t0 * t0
out0 = {}
for name, Z in (("Delta", Delta), ("Za", Za), ("Zb", Zb)):
    astar, bstar = wts[name]; qstar = astar - bstar
    assert max(abd(mono)[0] - abd(mono)[1] + abd(mono)[2] for mono in Z.d) == qstar
    sel = LP({mono: cf for mono, cf in Z.d.items() if counts(mono) == (qstar, 0, 0)})
    out0[name] = sel.subs({mv: LP.const(1)})
ok0 = out0["Delta"] == 2 * T * P**2 * E**-2
ok0 &= out0["Za"] == -4 * t0 * T * P**3 * S**3 * E**-5
ok0 &= out0["Zb"] == 2 * (5 * t0 * t0 + 3) * T * P**3 * S**3 * E**-6
print("case j >= k (c - g0 = O(n)):  Delta ~ 2 T P^2/E^2 m^2,  Z_a ~ -4 t T P^3 S^3/E^5 m^6,  Z_b ~ 2 (5t^2+3) T P^3 S^3/E^6 m^7 :", ok0)
assert ok0

if len(sys.argv) > 1 and sys.argv[1] == "num":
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
    allv = Za.vars() | Zb.vars() | Delta.vars()
    orders = sorted(set(idx for (name, idx) in allv if name in ("t", "c2", "c3", "c0", "p")))
    for (k, j, seed) in [(2, 1, 1), (3, 1, 2), (3, 2, 3), (5, 3, 4)]:
        random.seed(seed)
        rnd = lambda: Fr(random.choice([-1, 1]) * random.randint(1, 9), random.randint(1, 7))
        theta = Fr(j, k)
        base = {("E", ()): abs(rnd()), ("lam", ()): rnd(), ("th", ()): theta}
        for idx in orders:
            base[("p", idx)] = rnd(); base[("g", idx)] = rnd(); base[("g0", idx)] = rnd()
        v0 = rnd()
        kapv = [evalLP(x, {("th", ()): theta}, {}) for x in kap]
        # exact limit values
        lim = dict(base)
        for idx in orders: lim[("c0", idx)] = base[("g0", idx)]
        if j > 1: lim[("lam", ())] = Fr(0)
        Lval = {nme: evalLP(out[nme], lim, {}) for nme in out}
        tj = {idx: evalLP(jet(g_(0, 0) * E**-1, *idx), base, {}) for idx in orders}
        line = []
        for s in (Fr(1, 10**3), Fr(1, 10**6)):
            n = s**k; nth = s**j
            val = dict(base)
            val[mv] = 1 / n; val[vv] = base[("lam", ())] / s + v0
            for idx in orders:
                val[("c0", idx)] = base[("g0", idx)] + kapv[0] * nth * base[("g", idx)]
                val[("t", idx)] = kapv[1] * nth / n * tj[idx]
                val[("c2", idx)] = kapv[2] * nth / n**2 * base[("g", idx)]
                val[("c3", idx)] = kapv[3] * nth / n**3 * base[("g", idx)]
            cache = {}
            for nme, Z in (("Delta", Delta), ("Za", Za), ("Zb", Zb)):
                astar, bstar = wts[nme]
                scaled = evalLP(Z, val, cache) * s ** (k * astar - j * bstar)
                assert Lval[nme] != 0
                line.append((nme, s, float(scaled / Lval[nme] - 1)))
        print("k = %d, j = %d:  Z n^(a* - b* theta) / L - 1  at s = 1e-3 and 1e-6:" % (k, j))
        okn = True
        for nme in ("Delta", "Za", "Zb"):
            r3, r6 = [x[2] for x in line if x[0] == nme]
            print("     %-5s %.3e  %.3e" % (nme, r3, r6))
            okn &= abs(r6) < 1e-3 and abs(r6) < abs(r3) / 100
        assert okn
    print("exact rational evaluation near the pole agrees with the leading coefficients L(lam, theta) (j = 1) and L(0, theta) (j >= 2)")

    # ---- j >= k:  c = g0 + c1 n + g n^rho,  rho = 1 + jp/k,  t_* = c1/E with independent random jets
    def evalsym(pol, val): return evalLP(pol, val, {})
    for (k, jp, seed) in [(2, 1, 5), (3, 2, 6), (4, 1, 7)]:
        random.seed(seed)
        rnd = lambda: Fr(random.choice([-1, 1]) * random.randint(1, 9), random.randint(1, 7))
        rho = 1 + Fr(jp, k)
        base = {("E", ()): abs(rnd()), ("th", ()): rho}
        for idx in orders:
            base[("p", idx)] = rnd(); base[("g", idx)] = rnd(); base[("g0", idx)] = rnd(); base[("tau", idx)] = rnd()
        lamv, v0 = rnd(), rnd()
        kapv = [evalLP(x, {("th", ()): rho}, {}) for x in kap]
        lim = dict(base)
        for idx in orders:
            lim[("c0", idx)] = base[("g0", idx)]; lim[("t", idx)] = base[("tau", idx)]
        Lval = {nme: evalLP(out0[nme], lim, {}) for nme in out0}
        tj = {idx: evalLP(jet(g_(0, 0) * E**-1, *idx), base, {}) for idx in orders}
        line = []
        for s_ in (Fr(1, 10**3), Fr(1, 10**6)):
            n = s_**k; nrho = s_**(k + jp)
            val = dict(base)
            val[mv] = 1 / n; val[vv] = lamv / s_ + v0
            for idx in orders:
                val[("c0", idx)] = base[("g0", idx)] + kapv[0] * nrho * base[("g", idx)]
                val[("t", idx)] = base[("tau", idx)] + kapv[1] * nrho / n * tj[idx]
                val[("c2", idx)] = kapv[2] * nrho / n**2 * base[("g", idx)]
                val[("c3", idx)] = kapv[3] * nrho / n**3 * base[("g", idx)]
            cache = {}
            for nme, Z in (("Delta", Delta), ("Za", Za), ("Zb", Zb)):
                qstar = wts[nme][0] - wts[nme][1]
                scaled = evalLP(Z, val, cache) * n ** qstar
                assert Lval[nme] != 0
                line.append((nme, float(scaled / Lval[nme] - 1)))
        print("k = %d, c = g0 + c1 n + g n^(1 + %d/%d):  Z n^(q*) / L0 - 1  at s = 1e-3 and 1e-6:" % (k, jp, k))
        okn = True
        for nme in ("Delta", "Za", "Zb"):
            r3, r6 = [x[1] for x in line if x[0] == nme]
            print("     %-5s %.3e  %.3e" % (nme, r3, r6))
            okn &= abs(r6) < 1e-3 and abs(r6) < abs(r3) / 100
        assert okn
    print("exact rational evaluation near the pole agrees with the leading coefficients L0 (case j >= k)")
