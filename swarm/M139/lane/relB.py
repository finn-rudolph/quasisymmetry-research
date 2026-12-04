"""Question B: the two algebraic relations Z_a, Z_b between m and v = D r on one torus.
From E11, E23 (linear in w = r_y, k = r_z): w = Wn/Delta, k = Kn/Delta.  Then
  Z_a := Delta^2 * E13   with D k computed by the chain rule (D m = 2 m v, D v = Psi from E33-E22),
  Z_b := Delta^2 * E12   with v_y = D w + s_y (v - w)   (from [D, d_y] = -s_y (D - d_y)).
Writes Z_a, Z_b (cleared of 1/m) to relB.sing for Singular.
"""
from lp import *
from torusB import *

def derive(pol, rules):
    r = LP()
    for var in pol.vars():
        assert var in rules, var
        r = r + pol.diffvar(var) * rules[var]
    return r

rules = {("m", ()): 2 * m * v, ("v", ()): Psi, ("q", ()): q * (2 * sy - 2 * py),
         ("py", ()): pyy, ("pz", ()): pyz, ("pyy", ()): pyyy, ("pyz", ()): pyyz, ("pzz", ()): pyzz,
         ("sy", ()): syy, ("sz", ()): syz, ("syz", ()): syyz, ("szz", ()): syzz}
wv, kv = ("w", ()), ("k", ())
mE11 = m * E11
A11, A12 = mE11.diffvar(wv), mE11.diffvar(kv)
A21, A22 = E23.diffvar(wv), E23.diffvar(kv)
zero = {wv: LP(), kv: LP()}
R1 = -(mE11.subs(zero)); R2 = -(E23.subs(zero))
Delta = A11 * A22 - A12 * A21
Wn = R1 * A22 - A12 * R2
Kn = A11 * R2 - A21 * R1
assert (A11 * Wn + A12 * Kn - R1 * Delta).iszero() and (A21 * Wn + A22 * Kn - R2 * Delta).iszero()
print("Delta =", Delta)
# D k and v_y times Delta^2
DKn, DWn, DDel = derive(Kn, rules), derive(Wn, rules), derive(Delta, rules)
Dk_D2 = DKn * Delta - Kn * DDel
Dw_D2 = DWn * Delta - Wn * DDel
# E13 * Delta^2
Za = -(Dk_D2 + sz * (v * Delta * Delta - Wn * Delta)) + (pz - sz) * v * Delta * Delta - 2 * Kn * Delta * v + py * Kn * Delta + (pyz - half * syz) * Delta * Delta
vy_D2 = Dw_D2 + sy * (v * Delta * Delta - Wn * Delta)
Zb = -vy_D2 + (2 * Wn * Delta + (sy - py) * Delta * Delta) * v - py * Wn * Delta \
     + m * m * q * ((-pz * sz + sz * sz + half * szz) * Delta * Delta + 2 * sz * Kn * Delta)
Za, minsa = clear_neg(Za); Zb, minsb = clear_neg(Zb)
print("Z_a: terms", len(Za.d), "cleared", minsa)
print("Z_b: terms", len(Zb.d), "cleared", minsb)
def deg(pol, name):
    return max((dict(mm).get((name, ()), 0) for mm in pol.d), default=0)
for nm, Z in (("Z_a", Za), ("Z_b", Zb)):
    print(nm, "degree in v:", deg(Z, "v"), " in m:", deg(Z, "m"), " in q:", deg(Z, "q"))
# s-jets are written t.. in Singular (syz is a reserved word there)
ren = lambda var: ("t" + var[0][1:]) if var[0][0] == "s" else var[0]
with open("relB.sing", "w") as fh:
    allv = sorted(set(ren(vv) for vv in (Za.vars() | Zb.vars())))
    order = ["v", "m"] + [n for n in allv if n not in ("v", "m")]
    fh.write("ring R = 0,(%s),dp;\n" % ",".join(order))
    fh.write("poly Za = %s;\n" % to_singular(Za, ren))
    fh.write("poly Zb = %s;\n" % to_singular(Zb, ren))
    fh.write("poly Del = %s;\n" % to_singular(clear_neg(Delta)[0], ren))
import pickle
pickle.dump((Za, Zb, Delta, Wn, Kn), open("relB.pkl", "wb"))
