"""Independent checks for the Question B relations.
(1) Z_a, Z_b against a direct pointwise linear solve, at random rational data:
    choose random rationals for m, v, q and the planar jets; solve E11 = E23 = 0 for (w, k); get Dv from E33-E22;
    solve D(E11) = D(E23) = 0 (linear in Dw, Dk) with exact rational arithmetic; then
        Delta^2 * E13(Dk)                     must equal Z_a,
        Delta^2 * E12(v_y = Dw + s_y (v - w)) must equal Z_b.
    (The symbolic route in relB.py differentiates the quotients Wn/Delta, Kn/Delta instead.)
(2) Newton-polygon data used in the proof: degrees in m of the coefficients of v^i and the extreme coefficients.
"""
from lp import *
from torusB import *
import pickle, random
from fractions import Fraction
Za, Zb, Delta, Wn, Kn = pickle.load(open("relB.pkl", "rb"))

def derive(pol, rules):
    r = LP()
    for var in pol.vars():
        assert var in rules, var
        r = r + pol.diffvar(var) * rules[var]
    return r
Dw, Dk = V("Dw"), V("Dk")
rules = {("m", ()): 2 * m * v, ("v", ()): Psi, ("q", ()): q * (2 * sy - 2 * py), ("w", ()): Dw, ("k", ()): Dk,
         ("py", ()): pyy, ("pz", ()): pyz, ("pyy", ()): pyyy, ("pyz", ()): pyyz, ("pzz", ()): pyzz,
         ("sy", ()): syy, ("sz", ()): syz, ("syz", ()): syyz, ("szz", ()): syzz}
DE11 = derive(E11, rules); DE23 = derive(E23, rules)

def ev(pol, val):
    tot = Fraction(0)
    for mono, c in pol.d.items():
        t = c
        for (n, _), e in mono:
            t *= val[n] ** e
        tot += t
    return tot

random.seed(7)
names_num = "m v q py pz pyy pyz pzz pyyy pyyz pyzz sy sz syy syz szz syyz syzz".split()
ok = True
for trial in range(40):
    val = {n: Fraction(random.randint(-9, 9), random.randint(1, 7)) for n in names_num}
    val["m"] = abs(val["m"]) + 1; val["q"] = abs(val["q"]) + Fraction(1, 3)
    # solve E11 = E23 = 0 for w, k (linear)
    def lin2(e1, e2, n1, n2, val):
        base = dict(val); base[n1] = Fraction(0); base[n2] = Fraction(0)
        c1, c2 = ev(e1, base), ev(e2, base)
        b1 = dict(base); b1[n1] = Fraction(1)
        b2 = dict(base); b2[n2] = Fraction(1)
        a11, a21 = ev(e1, b1) - c1, ev(e2, b1) - c2
        a12, a22 = ev(e1, b2) - c1, ev(e2, b2) - c2
        det = a11 * a22 - a12 * a21
        return (-c1 * a22 + c2 * a12) / det, (-a11 * c2 + a21 * c1) / det
    try:
        val["w"], val["k"] = lin2(E11, E23, "w", "k", val)
        val["Dw"], val["Dk"] = lin2(DE11, DE23, "Dw", "Dk", val)
    except ZeroDivisionError:
        continue
    assert ev(E11, val) == 0 and ev(E23, val) == 0 and ev(DE11, val) == 0 and ev(DE23, val) == 0
    Del = ev(Delta, val)
    e13 = ev(E13(Dk), val)
    vy = val["Dw"] + val["sy"] * (val["v"] - val["w"])
    val["vy"] = vy
    e12 = ev(E12(V("vy")), val)
    ok &= (Del * Del * e13 == ev(Za, val)) and (Del * Del * e12 == ev(Zb, val))
print("(1) Z_a = Delta^2*E13 and Z_b = Delta^2*E12 at 40 random rational points (direct linear solve):", ok)
assert ok

def coeff(pol, i, j):
    """coefficient of v^i m^j as LP in the remaining variables"""
    r = {}
    for mono, c in pol.d.items():
        d = dict(mono)
        if d.get(("v", ()), 0) == i and d.get(("m", ()), 0) == j:
            d.pop(("v", ()), None); d.pop(("m", ()), None)
            r[tuple(sorted(d.items()))] = c
    return LP(r)
def degm(pol, i):
    return max((dict(mono).get(("m", ()), 0) for mono in pol.d if dict(mono).get(("v", ()), 0) == i), default=None)
print("(2) max degree in m of the coefficient of v^i, i = 3,2,1,0:")
print("    Z_a:", [degm(Za, i) for i in (3, 2, 1, 0)], "   Z_b:", [degm(Zb, i) for i in (3, 2, 1, 0)])
chk = True
chk &= coeff(Za, 3, 1) == 16 * py * py * pz
chk &= coeff(Za, 1, 5) == -16 * pz**3 * q * q * sz * sz
chk &= coeff(Zb, 3, 3) == 16 * py * pz * pz * q
chk &= coeff(Zb, 2, 5) == 8 * pz**3 * q * q * sz
chk &= coeff(Zb, 0, 7) == 6 * pz**3 * q**3 * sz**3
chk &= [degm(Za, i) for i in (3, 2, 1, 0)] == [1, 3, 5, 5] and [degm(Zb, i) for i in (3, 2, 1, 0)] == [3, 5, 5, 7]
print("    vertex coefficients: Z_a[v^3 m] = 16 py^2 pz, Z_a[v m^5] = -16 pz^3 q^2 sz^2,")
print("    Z_b[v^3 m^3] = 16 py pz^2 q, Z_b[v^2 m^5] = 8 pz^3 q^2 sz, Z_b[m^7] = 6 pz^3 q^3 sz^3 :", chk)
assert chk

# (3) numerical illustration of the Newton polygons (not part of the proof): growth exponents of the three roots v(m)
#     of Z_a and of Z_b between m = 1e4 and m = 1e6 at random jets with py*pz*sz != 0.
import numpy as np
def cubic_coeffs(pol, val, mval):
    cs = []
    for i in (3, 2, 1, 0):
        tot = 0.0
        for mono, c in pol.d.items():
            d = dict(mono)
            if d.get(("v", ()), 0) != i: continue
            t = float(c)
            for (n, _), e in mono:
                if n == "v": continue
                t *= (mval if n == "m" else float(val[n])) ** e
            tot += t
        cs.append(tot)
    return cs
random.seed(11)
print("(3) growth exponents d log|v| / d log m of the roots (sorted), three random jets:")
for trial in range(3):
    val = {n: Fraction(random.randint(-9, 9), random.randint(1, 7)) for n in names_num}
    for n in ("py", "pz", "sz"):
        if val[n] == 0: val[n] = Fraction(1, 2)
    val["q"] = abs(val["q"]) + Fraction(1, 3)
    out = []
    for pol in (Za, Zb):
        r1 = np.sort(np.abs(np.roots(cubic_coeffs(pol, val, 1e4))))
        r2 = np.sort(np.abs(np.roots(cubic_coeffs(pol, val, 1e6))))
        out.append(np.round(np.log(r2 / r1) / np.log(100.0), 2))
    print("    Z_a:", out[0], "  Z_b:", out[1])

# (4) the branch N(F) = 0 (p_z = 0 identically, so p_yz = p_zz = p_yyz = p_yzz = 0), used for shells (Theorem B'):
#     Newton-polygon data of Z_a, Z_b restricted to this branch.
Z0 = LP()
sub0 = {(n, ()): Z0 for n in ["pz", "pyz", "pzz", "pyyz", "pyzz"]}
Za0, Zb0, Del0 = Za.subs(sub0), Zb.subs(sub0), Delta.subs(sub0)
def coeff(pol, i, j=None):
    """coefficient of v^i (and m^j if given) as an LP in the remaining variables"""
    out = LP()
    for mono, c in pol.d.items():
        d = dict(mono)
        if d.get(("v", ()), 0) != i: continue
        if j is not None and d.get(("m", ()), 0) != j: continue
        rest = tuple((vv, e) for vv, e in mono if vv[0] != "v" and (j is None or vv[0] != "m"))
        out = out + LP({rest: c})
    return out
def degm(pol):
    return max((dict(mm).get(("m", ()), 0) for mm in pol.d), default=-1)
ok4 = (Del0 == -2 * py * py)
ok4 &= [degm(coeff(Za0, i)) for i in (3, 2, 1, 0)] == [-1, 1, 1, 3]
ok4 &= [degm(coeff(Zb0, i)) for i in (3, 2, 1, 0)] == [-1, 1, 3, 3]
ok4 &= (coeff(Za0, 2, 1) == -36 * py**3 * sz) and (coeff(Za0, 0, 3) == -5 * py**3 * q * sz**3)
ok4 &= (coeff(Zb0, 1, 3) == 24 * py**3 * q * sz * sz)
ok4 &= (coeff(Zb0, 2, 1) == 4 * py * py * (py * py + py * sy - pyy)) and (coeff(Zb0, 2, 0) == Z0)
print("(4) branch p_z = 0: Delta = -2 py^2; deg_m of the coefficients of v^3..v^0: Z_a [-,1,1,3], Z_b [-,1,3,3];")
print("    Z_a[v^2 m] = -36 py^3 sz, Z_a[m^3] = -5 py^3 q sz^3, Z_b[v m^3] = 24 py^3 q sz^2, Z_b[v^2] = 4 py^2 (py^2 + py sy - pyy) m :", ok4)
assert ok4

# (5) leading coefficients of the order-2 roots (Remark 3 after Theorem C): Z_a edge v^3 m, v^2 m^3, v m^5; Z_b edge v^3 m^3, v^2 m^5
c23 = coeff(Za, 2, 3)
ok5 = (c23 == 4 * pz * pz * q * (py * sz - py * pz + pyz)) and (coeff(Za, 3, 1) == 16 * py * py * pz) and (coeff(Za, 1, 5) == -16 * pz**3 * q * q * sz * sz)
ok5 &= (coeff(Zb, 3, 3) == 16 * py * pz * pz * q) and (coeff(Zb, 2, 5) == 8 * pz**3 * q * q * sz)
# lambda_b = -pz q sz/(2 py) inserted in 16 py^2 pz lam^2 + c23 lam - 16 pz^3 q^2 sz^2, times 2 py:
ok5 &= (8 * py * pz**3 * q * q * sz * sz - c23 * pz * q * sz - 32 * py * pz**3 * q * q * sz * sz == -4 * pz**3 * q * q * sz * (7 * py * sz - py * pz + pyz))
print("(5) order-2 roots: Z_a: 16 py^2 pz lam^2 + 4 pz^2 q (py sz - py pz + pyz) lam - 16 pz^3 q^2 sz^2 = 0; Z_b: lam = -pz q sz/(2 py);")
print("    they agree iff 7 py sz - py pz + pyz = 0 :", ok5)
assert ok5
