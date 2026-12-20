"""M309 referee: compare Grad-Shafranov on the Boozer disk (ref_gs.py -> gs_mine.json, exact, symbolic, i1 = 1)
with the strict P6/P7/P8 fibres: the referee's (ref_solve.py -> myfibre_7.json) and the lane's (solve.py, solve8.py ->
fibre_P6.json, fibre_P7.json, fibre_P8.json), in the up-down symmetric gauge f3 = f5 = 0.
Dictionary: j2 = i1/2, j4 = i2/4, j6 = i3/8, pp4 = P2, pp6 = P3, pp8 = P4 (q = 2 psi), b20 = GS b20.
Also checks that the strict formulas are invariant under (j, pp) -> (l j, l^2 pp), I -> l I (the GS scaling).
Usage (repo root): SW_CORES=6-7 swarm/sw run M309 swarm/M309/review/ref_cmp_gs.py
"""
import json
import sympy as sp

gs = json.load(open("scratch/M309_ref/gs_mine.json"))
i2, i3, P2, P3, P4 = sp.symbols("i2 i3 P2 P3 P4")
loc = {"i2": i2, "i3": i3, "P2": P2, "P3": P3, "P4": P4}
G = {k_: sp.expand(sp.sympify(v_.replace("^", "**"), locals=loc)) for k_, v_ in gs.items()}
b20, j2, j4, j6, pp6, f3, f5, lam = sp.symbols("b2_0 j2 j4 j6 pp6 f3 f5 lam")
dic = {j2: sp.Rational(1, 2), j4: i2/4, j6: i3/8, pp6: P3, b20: G["b2_0"], f3: 0, f5: 0}
ok = True


def check(label, strict, gsval, scale_deg=0):
    global ok
    hom = sp.simplify(strict.subs({j2: lam*j2, j4: lam*j4, j6: lam*j6, pp6: lam**2*pp6}, simultaneous=True)
                      - lam**scale_deg*strict) == 0
    eq = sp.expand(sp.together(strict.subs(dic)) - gsval) == 0
    ok &= hom and eq
    print(f"   {label}: strict = GS: {eq}; scaling-homogeneous: {hom}")


# GS itself: b02 = 3 b20 - 2, b11 = f2 = 0, pp4 = -j2^2 (16 b20 - 17)/2 at j2 = 1/2
print("strict P5 relations at GS:")
print("   b02 = 3 b20 - 2:", sp.expand(G["b2_2"] - 3*G["b2_0"] + 2) == 0, "; b11 = f2 = 0:", G["b2_1"] == 0 == G["f2"],
      "; pp4 = P2 = -(16 b20 - 17)/8:", sp.expand(P2 + (16*G["b2_0"] - 17)/8) == 0, "; I4 = j2:", G["I4"] == sp.Rational(1, 2))
ok &= sp.expand(G["b2_2"] - 3*G["b2_0"] + 2) == 0 and G["b2_1"] == 0 and G["f2"] == 0
ok &= sp.expand(P2 + (16*G["b2_0"] - 17)/8) == 0 and G["I4"] == sp.Rational(1, 2)

mine = json.load(open("scratch/M309_ref/myfibre_7.json"))
ml = {"b2_0": b20, "j2": j2, "j4": j4, "j6": j6, "pp6": pp6, "f3": f3, "f5": f5}
M = {k_: sp.sympify(v_, locals=ml) for blk in mine.values() for k_, v_ in blk.items()}
print("referee's strict fibres vs GS:")
for nm in ["b3_0", "b3_1", "b3_2", "b3_3"] + [f"b4_{i}" for i in range(5)] + ["f4"] + [f"b5_{i}" for i in range(6)]:
    check(nm, M[nm], G[nm])
check("f3 (gauge 0)", f3, G["f3"])
check("f5 (gauge 0)", f5, G["f5"])
check("I6", M["I6"], G["I6"], 1)
check("I8", M["I8"], G["I8"], 1)

# the lane's fibres
ll = {"b20": b20, "j2": j2, "j4": j4, "j6": j6, "pp6": pp6, "F3_0": f3, "F5_0": f5, "pp4": sp.Symbol("pp4")}
L6 = json.load(open("scratch/M309_ref/fibre_P6.json"))
L7 = json.load(open("scratch/M309_ref/fibre_P7.json"))["P7"][0]
L8 = json.load(open("scratch/M309_ref/fibre_P8.json"))
lname = {"c30": "b3_0", "c21": "b3_1", "c12": "b3_2", "c03": "b3_3", "e40": "b4_0", "e31": "b4_1", "e22": "b4_2",
         "e13": "b4_3", "e04": "b4_4", "F4_0": "f4", "g50": "b5_0", "g41": "b5_1", "g32": "b5_2", "g23": "b5_3",
         "g14": "b5_4", "g05": "b5_5"}
print("lane's strict fibres vs GS:")
for src in (L6, L7, L8["P8"][0]):
    for k_, v_ in src.items():
        if k_ in lname:
            check(f"lane {k_}", sp.sympify(v_, locals=ll), G[lname[k_]])
check("lane I6", sp.sympify(L6["I6"], locals=ll), G["I6"], 1)
check("lane I8", sp.sympify(L8["I8"], locals=ll), G["I8"], 1)
print("PASS: strict P6/P7/P8 (gauge f3 = f5 = 0) = GS on the Boozer disk through b_5, exact in all profiles"
      if ok else "FAIL")
