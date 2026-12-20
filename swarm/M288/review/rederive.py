"""Referee of M288: independent re-derivation of the rows R.1-R.6 (layer A), their concrete form
(layer K) and the sources (15)-(16), with the engine dalg.py (pure Python, no sympy).

The formulas compared against are typed from swarm/M288/rows_identities.md (sections 2-5) and from
swarm/X186/rotation.md section 1 (concrete coefficients), not imported from rows_check.py.
Run: swarm/sw run M288 swarm/M288/review/rederive.py [--deep=N]
"""
import sys
import time

sys.path.insert(0, "swarm/M288/review")
from dalg import (Env, add, sub, mul, prod, scale, const, at, coeff, without, subs, atoms, is_zero,
                  by_power, degree_in, show, power, NCHECK, Fr)

T0 = time.time()
DEEP = [int(a.split("=")[1]) if "=" in a else 2 for a in sys.argv if a.startswith("--deep")]
STATE = ["y", "d", "u", "e", "s", "h", "w", "r"]
WT = dict(zip(STATE, [0, 1, 1, 2, 3, 1, 5, 3]))
FORC = ["ph1", "ph2", "ph3", "ph4", "phh"]


def lin(*pairs):
    """sum of coefficient * atom-poly"""
    return add(*[mul(a, b) for a, b in pairs])


def derive(env, k, label):
    """The rows of section 2 from (4), the bracket at the modes and the definitions, by direct
    computation. k: dict of coefficient polynomials. Returns dict of rows (unscaled)."""
    y, d, u, e, s, h, w, r = [at(v) for v in STATE]
    D, kap, m = k["D"], k["kap"], k["m"]
    out = {}
    Py = lin((k["al"], y), (k["be"], d), (k["ga"], u), (const(1), k["ph1"]))
    Pu = lin((prod(k["B"], D), y), (k["py"], y), (k["pd"], d), (k["pu"], u), (const(1), k["ph2"]))
    Xy = lin((k["c"], e), (k["de"], h), (k["jy"], y), (k["jd"], d), (k["ju"], u), (const(1), k["ph3"]))
    Xd = lin((prod(k["f"], D), u), (k["ly"], y), (k["ld"], d), (k["lu"], u), (const(1), k["ph4"]))
    Xu = add(s, prod(k["c"], k["B"], D, d))
    env.set("P", "y", Py)
    env.set("P", "d", e)
    env.set("P", "u", Pu)
    env.set("P", "h", k["phh"])
    env.set("X", "y", Xy)
    env.set("X", "d", Xd)
    env.set("X", "u", Xu)
    env.set("X", "h", at("Xh"))
    env.set("X", "s", at("Xs"))
    env.modes |= {"Xh", "Xs", "PE"}
    # P e from the bracket at y: X(P y) - P(X y) - kap P y - m D y = 0, P(X y) contains c P e
    env.set("P", "e", at("PE"))
    br = sub(sub(env.X(Py), env.P(Xy)), add(mul(kap, Py), prod(m, D, y)))
    is_zero(add(coeff(br, "PE"), k["c"]), label + ": coefficient of P e in the bracket at y is -c")
    rest = without(br, {"PE"})
    Pe = mul(k["cinv"], rest)
    out["cPe"] = rest
    env.set("P", "e", Pe)
    # X e from the bracket at d
    Xe = add(env.P(Xd), mul(kap, e), prod(m, D, d))
    env.set("X", "e", Xe)
    # P s: s = X u - c B D d, P(X u) from the bracket at u
    Ps = sub(sub(env.X(Pu), add(mul(kap, Pu), prod(m, D, u))), env.P(prod(k["c"], k["B"], D, d)))
    env.set("P", "s", Ps)
    # the constraint: bracket at e
    R0raw = sub(sub(env.X(Pe), env.P(Xe)), add(mul(kap, Pe), prod(m, D, e)))
    cXh, cXs = coeff(R0raw, "Xh"), coeff(R0raw, "Xs")
    out.update(Pe=Pe, Xe=Xe, Ps=Ps, R0raw=R0raw, cXh=cXh, cXs=cXs)
    # P w, P r: w = X h + A X s, r = A X h, P(X h), P(X s) by the bracket at h and s
    PXh = sub(env.X(k["phh"]), add(mul(kap, k["phh"]), prod(m, D, h)))
    PXs = sub(env.X(Ps), add(mul(kap, Ps), prod(m, D, s)))
    env.set("P", "Xh", PXh)
    env.set("P", "Xs", PXs)
    Pw_raw = env.P(add(at("Xh"), mul(k["A"], at("Xs"))))
    Pr_raw = env.P(mul(k["A"], at("Xh")))
    out.update(Pw_raw=Pw_raw, Pr_raw=Pr_raw)
    return out


# =====================================================================================
print("=" * 90)
print("LAYER A (abstract names), derived by direct computation")
COEF = "c de B A H kap m al be f py pd pu bar jy jd ju ly ld lu D".split()
EA = Env(modes=STATE + FORC)
EA.set("T", "c", scale(at("jd"), -1))
EA.set("T", "de", sub(mul(at("al"), at("de")), mul(at("c"), at("H"))))
EA.set("T", "A", {})
EA.set("T", "D", {})
EA.set("X", "D", {})
K = {n: at(n) for n in COEF}
K["cinv"] = at("c", -1)
K["ga"] = prod(K["A"], K["H"], K["c"])
for i, n in enumerate(FORC):
    K[n] = at(n)
R = derive(EA, K, "A")
c, ci, de, B, A, H, kap, m, al, be, f = [K[n] for n in "c cinv de B A H kap m al be f".split()]
py, pd, pu, bar, jy, jd, ju, ly, ld, lu, D = [K[n] for n in "py pd pu bar jy jd ju ly ld lu D".split()]
ga = K["ga"]
y, d, u, e, s, h, w, r = [at(v) for v in STATE]
ph1, ph2, ph3, ph4, phh = [at(n) for n in FORC]
T, X, P = EA.T, EA.X, EA.P
one = const(1)

# ---- the md formulas, typed from rows_identities.md section 2
J = prod(ci, be, f)
M = scale(prod(ci, add(m, prod(ju, B))), -1)
I = mul(de, B)
U1 = add(mul(f, pd), m)
U2 = add(T(f), mul(f, pu))
V1 = sub(add(mul(B, ju), mul(pd, f)), m)
Cd = add(sub(mul(B, jd), T(mul(c, B))), prod(pu, c, B))
CY = sub(scale(T(mul(f, B)), -1), mul(U2, B))
CE = sub(sub(mul(M, c), U1), m)
Delta = sub(mul(be, J), prod(ga, ga, B))
eps_y = sub(add(X(al), mul(be, ly)), add(T(jy), mul(ju, py), mul(kap, al)))
eps_d = sub(add(X(be), mul(al, jd), mul(be, ld)), add(mul(jy, be), T(jd), mul(ju, pd), mul(kap, be)))
eps_u = sub(add(X(ga), mul(al, ju), mul(be, lu)), add(mul(jy, ga), T(ju), mul(ju, pu), mul(kap, ga)))
S_e = add(X(ph1), scale(mul(add(jy, kap), ph1), -1), scale(mul(ju, ph2), -1), mul(al, ph3),
          scale(P(ph3), -1), mul(be, ph4), scale(mul(de, phh), -1))
cPe_md = add(prod(be, f, D, u), mul(ga, add(s, prod(c, B, D, d))), scale(prod(add(m, mul(ju, B)), D, y), -1),
             prod(al, c, e), prod(c, H, h), mul(eps_y, y), mul(eps_d, d), mul(eps_u, u), S_e)
is_zero(sub(R["cPe"], cPe_md), "A1 c Pe (md)")
a_ = {"y": add(mul(M, D), mul(ci, eps_y)), "d": add(prod(ga, B, D), mul(ci, eps_d)),
      "u": add(mul(J, D), mul(ci, eps_u)), "e": al, "s": mul(A, H), "h": H}
Pe_md = add(*[mul(a_[v], at(v)) for v in a_], mul(ci, S_e))
is_zero(sub(R["Pe"], Pe_md), "A1 Pe (md)")
nu_y = add(T(ly), mul(ly, al), mul(lu, py))
nu_d = add(T(ld), mul(ly, be), mul(lu, pd))
nu_u = add(T(lu), mul(ly, ga), mul(lu, pu))
S_x = add(prod(f, D, ph2), mul(ly, ph1), mul(lu, ph2), P(ph4))
b_ = {"y": add(prod(f, B, D, D), mul(add(mul(f, py), mul(lu, B)), D), nu_y), "d": add(mul(U1, D), nu_d),
      "u": add(mul(U2, D), nu_u), "e": add(ld, kap)}
Xe_md = add(*[mul(b_[v], at(v)) for v in b_], S_x)
is_zero(sub(R["Xe"], Xe_md), "A2 Xe (md)")
Ys = sub(add(mul(B, jy), X(B)), mul(kap, B))
sg = {}
for x_, (px, jx, lx) in {"y": (py, jy, ly), "d": (pd, jd, ld), "u": (pu, ju, lu)}.items():
    sg[x_] = sub(add(X(px), mul(py, jx), mul(pd, lx)), mul(kap, px))
S_s = add(mul(add(mul(B, D), py), ph3), mul(pd, ph4), X(ph2), scale(mul(kap, ph2), -1))
as_ = {"y": add(mul(Ys, D), sg["y"]), "d": add(mul(Cd, D), sg["d"]), "u": add(mul(V1, D), sg["u"]),
       "e": mul(py, c), "s": pu, "h": add(mul(I, D), mul(py, de))}
Ps_md = add(*[mul(as_[v], at(v)) for v in as_], S_s)
is_zero(sub(R["Ps"], Ps_md), "A3 Ps (md)")
is_zero(coeff(coeff(R["Ps"], "e"), "D"), "A3: no D e term in P s")
# constraint
is_zero(sub(R["cXh"], H), "A4 coefficient of X h is H")
is_zero(sub(R["cXs"], mul(A, H)), "A4 coefficient of X s is A H")
R0 = add(without(R["R0raw"], {"Xh", "Xs"}), mul(H, w))
is_zero(sub(R["R0raw"], subs(R0, {"w": add(at("Xh"), mul(A, at("Xs")))})), "A4: X h, X s only through H w")
assert not ({"r", "Xh", "Xs"} & atoms(R0))
bek = add(ld, kap)
kk = {
    "y": add(X(a_["y"]), scale(T(b_["y"]), -1), mul(a_["y"], jy), mul(a_["d"], ly),
             scale(mul(b_["u"], add(mul(B, D), py)), -1), scale(mul(add(bek, kap), a_["y"]), -1)),
    "d": add(X(a_["d"]), scale(T(b_["d"]), -1), mul(a_["y"], jd), mul(a_["d"], ld), prod(a_["u"], c, B, D),
             mul(al, b_["d"]), scale(mul(b_["y"], be), -1), scale(mul(b_["u"], pd), -1),
             scale(mul(add(bek, kap), a_["d"]), -1)),
    "u": add(X(a_["u"]), scale(T(b_["u"]), -1), mul(a_["y"], ju), mul(a_["d"], add(mul(f, D), lu)),
             mul(al, b_["u"]), scale(mul(b_["y"], ga), -1), scale(mul(b_["u"], pu), -1),
             scale(mul(add(bek, kap), a_["u"]), -1)),
    "e": add(X(al), scale(T(bek), -1), mul(a_["y"], c), scale(b_["d"], -1), scale(mul(kap, al), -1),
             scale(mul(m, D), -1)),
    "s": add(X(a_["s"]), a_["u"], scale(mul(add(bek, kap), a_["s"]), -1)),
    "h": add(X(a_["h"]), mul(a_["y"], de), scale(mul(add(bek, kap), a_["h"]), -1)),
}
S_0 = add(X(mul(ci, S_e)), scale(P(S_x), -1), mul(a_["y"], ph3), mul(a_["d"], ph4), mul(al, S_x),
          scale(mul(b_["y"], ph1), -1), scale(mul(b_["u"], ph2), -1), scale(prod(add(bek, kap), ci, S_e), -1))
R0_md = add(mul(H, w), *[mul(kk[v], at(v)) for v in kk], S_0)
is_zero(sub(R0, R0_md), "A4 constraint (md)")
print("A1-A4 as in rows_identities.md section 2: equal to the direct computation (constraint: %d terms)" % len(R0))
# P r, P w
cXh_w, cXs_w = coeff(R["Pw_raw"], "Xh"), coeff(R["Pw_raw"], "Xs")
is_zero(sub(cXs_w, mul(A, pu)), "A5 coefficient of X s in P w is A pu")
is_zero(sub(cXh_w, mul(A, as_["h"])), "A5 coefficient of X h in P w is A (I D + py de)")
Pw = add(mul(pu, w), mul(sub(as_["h"], bar), r), without(R["Pw_raw"], {"Xh", "Xs"}))
diff = sub(R["Pw_raw"], subs(Pw, {"w": add(at("Xh"), mul(A, at("Xs"))), "r": mul(A, at("Xh"))}))
is_zero(subs(diff, {"pu": mul(A, bar)}), "A5 P w in (w, r), using pu = A bar")
assert not ({"Xh", "Xs"} & atoms(Pw))
ww = {
    "y": add(X(as_["y"]), mul(as_["y"], jy), mul(as_["d"], ly), mul(as_["e"], b_["y"]), scale(mul(kap, as_["y"]), -1)),
    "d": add(X(as_["d"]), mul(as_["y"], jd), mul(as_["d"], ld), prod(as_["u"], c, B, D), mul(as_["e"], b_["d"]),
             scale(mul(kap, as_["d"]), -1)),
    "u": add(X(as_["u"]), mul(as_["y"], ju), mul(as_["d"], add(mul(f, D), lu)), mul(as_["e"], b_["u"]),
             scale(mul(kap, as_["u"]), -1)),
    "e": add(X(as_["e"]), mul(as_["y"], c), mul(as_["e"], b_["e"]), scale(mul(kap, as_["e"]), -1)),
    "s": add(X(pu), as_["u"], scale(mul(kap, pu), -1), scale(mul(m, D), -1)),
    "h": add(X(as_["h"]), mul(as_["y"], de), scale(mul(kap, as_["h"]), -1)),
}
S_w = add(X(phh), scale(mul(kap, phh), -1),
          mul(A, add(X(S_s), scale(mul(kap, S_s), -1), mul(as_["y"], ph3), mul(as_["d"], ph4), mul(as_["e"], S_x))))
Pw_md = add(mul(pu, w), mul(sub(add(mul(I, D), mul(py, de)), bar), r), scale(prod(m, D, h), -1),
            mul(A, add(*[mul(ww[v], at(v)) for v in ww])), S_w)
is_zero(sub(Pw, Pw_md), "A5 P w (md)")
Pr = R["Pr_raw"]
assert not ({"Xs"} & atoms(Pr))
Pr_md = add(scale(prod(A, m, D, h), -1), mul(A, sub(X(phh), mul(kap, phh))))
is_zero(sub(Pr, Pr_md), "A5 P r (md)")
is_zero(sub(coeff(Pw, "w"), pu), "coefficient of w in P w is pu")
print("A5 P w (%d terms), P r as in the md; the coefficient of w is pu; A^-1 not used" % len(Pw))
EA.set("P", "w", Pw)
EA.set("P", "r", Pr)
# forcing orders of row 1 (rules with forcing)
R1f = EA.P(R0)


# ---- weights
def hom(p):
    return {mm: cc for mm, cc in p.items() if not any("ph" in a for a, _ in mm)}


def parts(row, shift):
    """row linear in the state with D-polynomial coefficients; returns {j: linear form in hat x} where
    j = 2 i + wt(x) - shift"""
    row = hom(row)
    out = {}
    for mm, cc in row.items():
        dd = dict(mm)
        xs = [a for a in dd if a in WT]
        assert len(xs) == 1 and dd[xs[0]] == 1, ("not linear in the state", mm)
        i = dd.get("D", 0)
        assert i >= 0
        j = 2 * i + WT[xs[0]] - shift
        dd.pop("D", None)
        m2 = tuple(sorted(dd.items()))
        out.setdefault(j, {})
        out[j][m2] = out[j].get(m2, 0) + cc
    return {j: {a: b for a, b in v.items() if b != 0} for j, v in out.items() if any(b != 0 for b in v.values())}


TR = {"y": hom(add(*[mul(K[k_], at(v)) for k_, v in (("al", "y"), ("be", "d"), ("ga", "u"))])),
      "d": e, "u": None, "e": hom(R["Pe"]), "s": hom(R["Ps"]), "h": {}, "w": hom(Pw), "r": hom(Pr)}
TR["u"] = hom(add(prod(B, D, y), mul(py, y), mul(pd, d), mul(pu, u)))
SC = {v: parts(TR[v], WT[v]) for v in STATE}
for v in "ydue sh".replace(" ", ""):
    assert max(SC[v], default=0) <= 1
    for row in SC[v].values():
        assert not ({"w", "r"} & atoms(row)), v
assert min(min(SC[v], default=0) for v in "yduesh") >= -3
assert max(SC["w"]) == 0 and min(SC["w"]) >= -5 and max(SC["r"]) <= 0
Mk = lambda kk_, v: SC[v].get(kk_, {})
# R.1 table of section 3
table = {
    ("y", 1): lin((be, d), (ga, u)), ("y", 0): mul(al, y),
    ("d", 1): e,
    ("u", 1): mul(B, y), ("u", 0): lin((pd, d), (pu, u)), ("u", -1): mul(py, y),
    ("e", 1): lin((mul(ga, B), d), (J, u), (mul(A, H), s)), ("e", 0): lin((M, y), (al, e)),
    ("e", -1): add(mul(ci, lin((eps_d, d), (eps_u, u))), mul(H, h)), ("e", -2): prod(ci, eps_y, y),
    ("s", 0): lin((Cd, d), (V1, u), (pu, s), (I, h)), ("s", -1): lin((Ys, y), (mul(py, c), e)),
    ("s", -2): lin((sg["d"], d), (sg["u"], u), (mul(py, de), h)), ("s", -3): mul(sg["y"], y),
}
for v in "yduesh":
    for k_ in range(-5, 3):
        is_zero(sub(Mk(k_, v), table.get((v, k_), {})), "R.1 table, row %s, lam^%d" % (v, k_))
print("R.1: the table of section 3 (M1, M0, M-1, M-2, M-3) equals the scaled transports; no w, r")
mW0 = add(mul(I, r), mul(A, lin((mul(Cd, f), u), (prod(V1, c, B), d), (sub(V1, m), s))), mul(pu, w))
mW1 = mul(A, lin((mul(c, Ys), e), (prod(B, c, f, py), y)))
is_zero(sub(Mk(0, "w"), mW0), "R.3 m_W^(0) (+ pu W)")
is_zero(sub(Mk(-1, "w"), mW1), "R.3 m_W^(1)")
is_zero(Mk(1, "w"), "R.3 no lam^1 in P W")
is_zero(sub(Mk(0, "r"), scale(prod(A, m, h), -1)), "P r-hat = -A m h-hat")
CS = parts(R0, 5)
assert max(CS) == 0 and min(CS) >= -5
C5, C4 = CS[0], CS[-1]
is_zero(sub(C5, lin((J, s), (H, w))), "R.4 C5 = J s + H w")
is_zero(sub(C4, lin((CY, y), (CE, e))), "R.4 C4 = CY y + CE e")
for j in CS:
    assert "r" not in atoms(CS[j])
# R.5: C5 o M1 (substitute hat x -> (M1 hat x))
M1 = {v: Mk(1, v) for v in STATE}
M0 = {v: Mk(0, v) for v in STATE}
is_zero(subs(C5, M1), "R.5 C5 o M1 = 0")
print("R.3, R.4, R.5 as in section 3")
# pivots
au = by_power(a_["u"], "D")
is_zero(sub(au.get(1, {}), J), "pivot: D-coefficient of u in P e is J")
ks = by_power(coeff(R0, "s"), "D")
assert max(ks) == 1
is_zero(sub(ks[1], J), "pivot: D-coefficient of s in (6) is J")
is_zero(sub(ks[0], add(mul(ci, eps_u), X(mul(A, H)), scale(prod(add(ld, mul(const(2), kap)), A, H), -1))),
        "pivot remainder of s in (6)")

# ---- R.6
t1 = time.time()
for v_ in ("y", "u", "e", "s", "w", "r"):
    EA.set("P", v_, hom(EA.rules["P"][v_]))
EA.set("P", "h", {})
R1 = EA.P(hom(R0))
PS = parts(R1, 5)
assert max(PS) == 0
Lrow = PS[0]
L_struct = add(mul(T(J), s), mul(T(H), w), subs(C5, {"s": M0["s"], "w": M0["w"]}), subs(C4, M1))
is_zero(sub(Lrow, L_struct), "R.6 L = T C5 + C5 M0 + C4 M1")
S1 = add(prod(f, Cd, ci), CY)
is_zero(add(V1, CE, scale(m, 4)), "F2: V1 + CE = -4 m")
is_zero(sub(S1, sub(scale(prod(f, B, jd, ci), 2), scale(T(mul(f, B)), 2))), "F1 first form")
is_zero(sub(S1, scale(mul(ci, T(prod(c, f, B))), -2)), "F1: S1 = -2 c^-1 T(c f B)")
Lf = add(mul(S1, lin((be, d), (ga, u))), mul(add(V1, CE), lin((mul(ga, B), d), (J, u))))
cs = add(T(J), mul(pu, J), scale(prod(m, A, H), -5))
cw = add(T(H), mul(pu, H))
L_md = add(Lf, mul(cs, s), prod(J, I, h), mul(cw, w), prod(H, I, r))
is_zero(sub(Lrow, L_md), "R.6 L = L_f + c_s s + J I h + c_w w + H I r (section 4)")
null = {"y": {}, "e": {}, "d": prod(A, ga, H), "u": scale(prod(A, be, H), -1), "s": Delta, "h": {}, "r": {}, "w": {}}
for v in STATE:
    is_zero(subs(M1[v], null), "null vector in ker M1 (%s)" % v)
is_zero(sub(subs(Lrow, null), mul(Delta, add(T(J), mul(pu, J), scale(prod(m, A, H), -1)))), "L on the null vector")
slow = sub(prod(J, Delta, cw), mul(H, subs(Lrow, null)))
is_zero(sub(slow, mul(Delta, add(mul(J, T(H)), scale(mul(H, T(J)), -1), prod(A, m, H, H)))), "slow factor")
print("R.6: L, F1, F2, c_s = TJ + pu J - 5 m A H, c_w = TH + pu H, h pivot J I, r coefficient H I; slow factor [%.1f s]"
      % (time.time() - t1))
# forcing orders
OPS = "TXP"


def order(p):
    best = 0
    for mm in p:
        for a_n, _ in mm:
            if "ph" in a_n:
                best = max(best, a_n.count("["))
    return best


print("forcing derivative orders: Pe %d, Xe %d, Ps %d, (6) %d, Pw %d, Pr %d" %
      (order(R["Pe"]), order(R["Xe"]), order(R["Ps"]), order(R0), order(Pw), order(Pr)))
assert (order(R["Pe"]), order(R["Xe"]), order(R["Ps"]), order(R0), order(Pw), order(Pr)) == (1, 1, 1, 2, 2, 1)
# P of forcing atoms of order k gives order k+1; P of a state variable brings forcing of order <= 2
# so row i has forcing order <= 2 + i.  Check on row 1 (with forcing):
print("forcing order of row 1 (with forcing): %d" % order(R1f))
assert order(R1f) == 3
# transverse D-degrees (E1a step 4) on (y, d, u, e, Pe-datum)
EA.modes.add("PEd")
savePe = EA.rules["P"]["e"]
EA.set("P", "e", at("PEd"))
XPe = add(EA.P(hom(R["Xe"])), mul(kap, at("PEd")), prod(m, D, e))
EA.set("P", "e", savePe)
degs = []
Xy_h = lin((c, e), (de, h), (jy, y), (jd, d), (ju, u))
Xd_h = lin((mul(f, D), u), (ly, y), (ld, d), (lu, u))
for row in (Xy_h, Xd_h, hom(R["Xe"]), XPe):
    degs.append(tuple(degree_in(coeff(row, v), "D") if coeff(row, v) else -1 for v in ("y", "d", "u", "e", "PEd")))
print("transverse D-degrees on (y,d,u,e,Pe) of Xy, Xd, Xe, X(Pe):", degs)
assert degs == [(0, 0, 0, 0, -1), (0, 0, 1, -1, -1), (2, 1, 1, 0, -1), (2, 2, 2, 1, 0)]

# ---- Lemma G by brute force on rows 2..N
if DEEP:
    t1 = time.time()
    Ri, top = R1, Lrow
    for i in range(2, DEEP[0] + 1):
        Ri = EA.P(Ri)
        PSi = parts(Ri, 4 + i)
        assert max(PSi) == 0, i
        is_zero(sub(PSi[0], subs(top, M1)), "Lemma G: top of row %d = top of row %d o M1" % (i, i - 1))
        top = PSi[0]
        kw = H
        for _ in range(i):
            kw = add(T(kw), mul(pu, kw))
        is_zero(sub(coeff(Ri, "w"), kw), "Lemma G (3): coefficient of w in row %d is (T + pu)^%d H" % (i, i))
        print("Lemma G row %d: %d terms, weight <= %d, top = (top of row %d) o M1, w coefficient (T+pu)^i H  [%.0f s]" %
              (i, len(Ri), 4 + i, i - 1, time.time() - t1), flush=True)
    # the reduced rows of sub-companion O: drop H w from (6) before iterating; six variables only
    Ai = sub(hom(R0), mul(H, w))
    Ri = None
    tops = []
    for i in range(0, DEEP[0] + 1):
        if i > 0:
            Ai = EA.P(Ai)
        assert not ({"w", "r"} & atoms(Ai)), i
        PSi = parts(Ai, 5 if i == 0 else 4 + i)
        assert max(PSi) == 0, ("reduced row order", i)
        tops.append(PSi[0])
        if i >= 2:
            is_zero(sub(PSi[0], subs(tops[i - 1], M1)), "reduced row %d: top = (top of row %d) o M1" % (i, i - 1))
    is_zero(sub(tops[0], mul(J, s)), "reduced row 0 top = J s")
    print("reduced rows (Hw dropped) 0..%d: orders (5,5,6,...,%d), no w, r; tops m_(i+1) = m_i M1  [%.0f s]"
          % (DEEP[0], 4 + DEEP[0], time.time() - t1), flush=True)

# =====================================================================================
print("=" * 90)
print("LAYER K: concrete coefficients typed from X186 rotation.md section 1, derived from scratch")
EK = Env(modes=STATE + ["sigma"])
EK.set("T", "rho", mul(at("t"), at("rho")))
EK.set("T", "b", scale(mul(add(at("q"), at("t")), at("b")), -1))
EK.set("T", "A", {})
EK.set("T", "dp", {})
EK.set("T", "D", {})
EK.set("X", "rho", mul(at("z"), at("b", -1)))   # X rho = z rho ell, ell = 1/(b rho)
EK.set("X", "D", {})
rho, b, A_, t_, z_, k_, q_ = [at(n) for n in "rho b A t z k q".split()]
Dk = at("D")
ell = prod(at("b", -1), at("rho", -1))
Lk = mul(A_, at("b", -1))
om = mul(Lk, at("rho", -2))
eta = mul(Lk, om)
g = scale(add(q_, t_), -1)
ck = scale(ell, -1)
B0 = scale(at("rho", -2), -1)
dek = mul(ck, rho)
Ip = mul(dek, B0)
fk = mul(ck, add(one, eta))
Qk = scale(add(one, eta), Fr(-1, 2))
alk = scale(mul(eta, t_), -1)
bek_ = sub(k_, mul(eta, z_))
Jk = mul(add(one, eta), bek_)
puk = scale(mul(eta, t_), 2)
chik = mul(sub(mul(eta, t_), g), at("b", -1))   # rotation.md: chi = (eta t - g)/b, H = chi/c
Hk = mul(chik, mul(scale(one, -1), mul(at("b"), rho)))   # 1/c = -b rho
is_zero(sub(Hk, mul(rho, sub(g, mul(eta, t_)))), "H = rho (g - eta t)")
ms = sub(EK.X(om), prod(ell, k_, om))
KK = {
    "c": ck, "cinv": scale(mul(at("b"), rho), -1), "de": dek, "B": B0, "A": A_, "kap": mul(ell, k_), "m": ms,
    "al": alk, "be": bek_, "ga": prod(A_, chik), "f": fk, "D": Dk,
    "py": scale(mul(om, t_), -2), "pd": scale(mul(om, z_), -2), "pu": puk,
    "jy": scale(mul(ell, k_), -1), "jd": mul(ell, q_), "ju": add(EK.X(Lk), prod(ell, k_, Lk)),
    "ly": scale(mul(ell, add(q_, mul(add(one, eta), t_))), -1), "ld": scale(prod(ell, add(one, eta), z_), -1),
    "lu": prod(ell, add(q_, mul(add(one, eta), t_)), Lk),
    "ph1": mul(Qk, at("sigma")), "ph2": scale(mul(om, at("sigma")), -1), "ph3": {},
    "ph4": scale(mul(fk, at("sigma")), Fr(1, 2)), "phh": prod(at("dp"), at("b", -1), at("sigma")),
}
is_zero(sub(mul(KK["c"], KK["cinv"]), one), "c * cinv = 1")
EK.set("P", "sigma", scale(prod(at("C"), Dk, at("sigma")), -1))
# K1-K8 directly
is_zero(add(EK.T(ck), KK["jd"]), "K1 T c = -jd")
is_zero(sub(sub(mul(alk, dek), EK.T(dek)), mul(ck, Hk)), "K2 al de - T de = c H")
bark = prod(scale(one, 2), A_, t_, at("b", -2), at("rho", -2))
is_zero(sub(puk, mul(A_, bark)), "K3 pu = A bar")
is_zero(add(KK["jy"], KK["kap"]), "K6 jy + kap = 0")
is_zero(sub(prod(ck, fk, B0), scale(prod(add(one, eta), at("b", -2), at("rho", -4)), -1)), "K7 c f B0 = -(1+eta)/(b^2 rho^4)")
ShatX = add(mul(sub(q_, t_), add(one, eta)), mul(eta, q_))       # (1+eta) hat S
is_zero(sub(mul(add(one, eta), EK.T(prod(ck, fk, B0))), scale(prod(ck, fk, B0, ShatX), 2)), "K8 (1+eta) T(c f B0) = 2 c f B0 (1+eta) hat S")
is_zero(sub(ShatX, add(scale(mul(q_, add(one, eta)), 2), mul(Hk, at("rho", -1)))), "K8 hat S = 2q + H/(rho(1+eta))")
# |B_*|^2 l^4 = (1+eta)/(b^2 rho^4): b^2 (1+eta) * ell^4
is_zero(sub(prod(at("b", 2), add(one, eta), power(ell, 4)), scale(prod(ck, fk, B0), -1)), "c f B0 = -|B*|^2 ell^4")
# the rows, concretely, from scratch
def homk(p):
    return {mm: cc for mm, cc in p.items() if not any("sigma" in a for a, _ in mm)}


RK = derive(EK, KK, "K")
# compare with the abstract layer under specialization? Instead: read R.1-R.6 directly in the concrete rows
is_zero(sub(RK["cXh"], Hk), "K: coefficient of X h in (6) is H")
is_zero(sub(RK["cXs"], mul(A_, Hk)), "K: coefficient of X s in (6) is A H")
R0k = add(without(RK["R0raw"], {"Xh", "Xs"}), mul(Hk, w))
is_zero(sub(RK["R0raw"], subs(R0k, {"w": add(at("Xh"), mul(A_, at("Xs")))})), "K: X h, X s only through H w")
cXh_k, cXs_k = coeff(RK["Pw_raw"], "Xh"), coeff(RK["Pw_raw"], "Xs")
is_zero(sub(cXs_k, mul(A_, puk)), "K: X s coefficient of P w")
Ihk = coeff(homk(RK["Ps"]), "h")
Pwk = add(mul(puk, w), mul(sub(Ihk, bark), r), without(RK["Pw_raw"], {"Xh", "Xs"}))
is_zero(sub(cXh_k, mul(A_, Ihk)), "K: X h coefficient of P w")
Prk = RK["Pr_raw"]
SRC = {"sigma"}


TRk = {"y": homk(EK.rules["P"]["y"]), "d": e, "u": homk(EK.rules["P"]["u"]), "e": homk(RK["Pe"]),
       "s": homk(RK["Ps"]), "h": {}, "w": homk(Pwk), "r": homk(Prk)}


def partsk(row, shift):
    row = homk(row)
    return parts(row, shift)


SCk = {v: partsk(TRk[v], WT[v]) for v in STATE}
M1k = {v: SCk[v].get(1, {}) for v in STATE}
M0k = {v: SCk[v].get(0, {}) for v in STATE}
# R.2 in E1b's letters: M1 U = (be d + A chi u, e, B0 y, J u + A chi B0 d + A H s, 0, 0)
r2 = {"y": lin((bek_, d), (prod(A_, chik), u)), "d": e, "u": mul(B0, y),
      "e": lin((Jk, u), (prod(A_, chik, B0), d), (mul(A_, Hk), s)), "s": {}, "h": {}, "w": {}, "r": {}}
for v in STATE:
    is_zero(sub(M1k[v], r2[v]), "K R.2 row %s (E1b letters)" % v)
for v in "yduesh":
    assert max(SCk[v], default=0) <= 1 and not any({"w", "r"} & atoms(row) for row in SCk[v].values())
assert max(SCk["w"]) == 0
CSk = parts(homk(R0k), 5)
assert max(CSk) == 0
is_zero(sub(CSk[0], lin((Jk, s), (Hk, w))), "K R.4 C5 = J s + H W")
is_zero(subs(CSk[0], M1k), "K R.5")
EK.set("P", "w", homk(Pwk))
EK.set("P", "r", homk(Prk))
R1k = EK.P(homk(R0k))
PSk = parts(homk(R1k), 5)
assert max(PSk) == 0
Lk_row = PSk[0]
# E1b R.6: L = L_f(d,u) + c_s s + J I' h + c_w W (+ H I' r), L_f = -4{f B0 S (be d + A chi u) + m_s (A chi B0 d + J u)}
Lf_E1b_times = scale(add(mul(prod(fk, B0, ShatX), lin((bek_, d), (prod(A_, chik), u))),
                         mul(add(one, eta), mul(ms, lin((prod(A_, chik, B0), d), (Jk, u))))), -4)   # (1+eta) L_f
Lf_k = add(mul(coeff(Lk_row, "d"), d), mul(coeff(Lk_row, "u"), u))
is_zero(sub(mul(add(one, eta), Lf_k), Lf_E1b_times), "K R.6 L_f = -4{f B0 hat S (be d + A chi u) + m_s (A chi B0 d + J u)} (E1b)")
is_zero(coeff(Lk_row, "y"), "K R.6 no y")
is_zero(coeff(Lk_row, "e"), "K R.6 no e")
is_zero(sub(coeff(Lk_row, "h"), mul(Jk, Ip)), "K R.6 h pivot J I'")
is_zero(sub(coeff(Lk_row, "s"), add(EK.T(Jk), mul(puk, Jk), scale(prod(ms, A_, Hk), -5))), "K c_s = TJ + pu J - 5 m_s A H")
is_zero(sub(coeff(Lk_row, "w"), add(EK.T(Hk), mul(puk, Hk))), "K c_w = TH + pu H")
is_zero(sub(coeff(Lk_row, "r"), mul(Hk, Ip)), "K r coefficient H I'")
# slow factor (E1b R.6 last clause) on y=e=0, d = A^2 chi H s/Delta, u = -A be H s/Delta, s = -(H/J) W, h = 0:
# J Delta L = J Delta (c_w W) + ... ; use W = J Delta, s = -H Delta, d = -A^2 chi H^2, u = A be H^2
Dk_ = sub(mul(bek_, Jk), prod(A_, A_, chik, chik, B0))
vec = {"y": {}, "e": {}, "s": scale(mul(Hk, Dk_), -1), "w": mul(Jk, Dk_), "d": scale(prod(A_, A_, chik, Hk, Hk), -1),
       "u": prod(A_, bek_, Hk, Hk), "h": {}, "r": {}}
for v in STATE:
    is_zero(subs(M1k[v], vec), "K slow vector in ker M1 (%s)" % v)
is_zero(subs(CSk[0], vec), "K slow vector in ker C5")
# L(vec) = J I' G W with G = (T(H/J) + A m (H/J)^2)/I'  =>  J * L(vec) = Delta * J^2 (J T(H/J) + A m H^2/J ) ... clear J:
# J I' G * W = (J T H - H T J + A m H^2)/J * W, W = J Delta  =>  L(vec) = Delta (J TH - H TJ + A m H^2)
is_zero(sub(subs(Lk_row, vec), mul(Dk_, add(mul(Jk, EK.T(Hk)), scale(mul(Hk, EK.T(Jk)), -1), prod(A_, ms, Hk, Hk)))),
        "K slow factor L = J I' G W (E1b R.6)")
is_zero(sub(Dk_, add(mul(add(one, eta), mul(bek_, bek_)), prod(A_, A_, chik, chik, at("rho", -2)))), "K Delta")
print("concrete R.2, R.4, R.5, R.6 exactly as in E1b section 0 (with hat S = q - t + eta q/(1+eta)), c_s, c_w, slow factor")
# sources (15), (16), concretely
xs_ = "X[sigma]"
Pe_src = sub(RK["Pe"], homk(RK["Pe"]))
is_zero(sub(coeff(Pe_src, xs_), mul(Qk, KK["cinv"])), "(15) Pe: (Q/c) X sigma")
oe = coeff(Pe_src, "sigma")
assert not ({"D", "C"} & atoms(oe))
is_zero(sub(Pe_src, add(mul(coeff(Pe_src, xs_), at(xs_)), mul(oe, at("sigma")))), "(15) Pe form")
Xe_src = sub(RK["Xe"], homk(RK["Xe"]))
lead = scale(prod(fk, add(om, scale(at("C"), Fr(1, 2))), Dk), -1)
ox = sub(coeff(Xe_src, "sigma"), lead)
assert not ({"D", "C"} & atoms(ox))
is_zero(sub(Xe_src, mul(coeff(Xe_src, "sigma"), at("sigma"))), "(15) Xe form")
Ps_src = sub(RK["Ps"], homk(RK["Ps"]))
is_zero(add(coeff(Ps_src, xs_), om), "(15) Ps: -omega X sigma")
os_ = coeff(Ps_src, "sigma")
assert not ({"D", "C"} & atoms(os_)), "Ps sigma coefficient is O_0"
is_zero(sub(os_, sub(scale(mul(KK["pd"], fk), Fr(1, 2)), ms)), "o_s = pd f/2 - m_s")
R0_src = sub(R0k, homk(R0k))
gc = mul(mul(ck, ck), add(at("rho", -2), power(add(om, at("C")), 2)))
xxs = "X[X[sigma]]"
is_zero(sub(coeff(R0_src, xxs), mul(Qk, KK["cinv"])), "(16) X^2 sigma coefficient Q/c")
csig = by_power(coeff(R0_src, "sigma"), "D")
assert max(csig) == 2
is_zero(sub(csig[2], prod(Qk, KK["cinv"], gc)), "(16) D^2 sigma coefficient (Q/c) g_c")
o1 = coeff(R0_src, xs_)
assert not ({"D", "C", "T[C]", "X[C]"} & atoms(o1))
for kk_ in (0, 1):
    for mm in csig.get(kk_, {}):
        assert sum(e_ for a_n, e_ in mm if a_n in ("C", "T[C]", "X[C]")) <= 1
others = without(R0_src, {"sigma", xs_, xxs})
is_zero(others, "(16): no other source atoms")
is_zero(sub(oe, mul(KK["cinv"], add(EK.X(Qk), mul(KK["ju"], om), scale(mul(bek_, fk), Fr(1, 2)),
                                   scale(prod(dek, at("dp"), at("b", -1)), -1)))), "o_e (section 5)")
is_zero(sub(ox, add(mul(KK["ly"], Qk), scale(mul(KK["lu"], om), -1), scale(EK.T(fk), Fr(1, 2)))), "o_x (section 5)")
# a few printed concrete values of section 5
Mk_ = scale(mul(KK["cinv"], add(ms, mul(KK["ju"], B0))), -1)
is_zero(sub(Mk_, scale(prod(A_, add(k_, z_), at("b", -1), at("rho", -2)), -2)), "M = -2A(k+z)/(b rho^2)")
Cdk = add(sub(mul(B0, KK["jd"]), EK.T(mul(ck, B0))), prod(puk, ck, B0))
is_zero(sub(Cdk, scale(prod(sub(mul(add(one, eta), t_), q_), at("b", -1), at("rho", -3)), 2)), "C_d = 2((1+eta)t - q)/(b rho^3)")
Ysk = sub(add(mul(B0, KK["jy"]), EK.X(B0)), mul(KK["kap"], B0))
is_zero(sub(Ysk, scale(prod(add(k_, z_), at("b", -1), at("rho", -3)), 2)), "Y_s = 2(k+z)/(b rho^3)")
U2k = add(EK.T(fk), mul(fk, puk))
CYk = sub(scale(EK.T(mul(fk, B0)), -1), mul(U2k, B0))
CYc = scale(prod(add(prod(power(A_, 4), t_), scale(prod(A_, A_, at("b", 2), at("rho", 2), q_), 3),
                     prod(at("b", 4), at("rho", 4), sub(q_, t_))), at("b", -5), at("rho", -7)), -2)
is_zero(sub(CYk, CYc), "C_Y (section 5)")
print("sources (15), (16) as stated in rows_identities.md section 5 (o_s free of D: O_0); o_e, o_x; M, C_d, Y_s, C_Y")
print()
print("ALL CHECKS PASSED: %d exact checks  [%.0f s]" % (NCHECK[0], time.time() - T0))
