"""M309. Compare the strict P8 fibre (solve8.py -> scratch/M309_ref/fibre_P8.json) with Grad-Shafranov on the Boozer disk
at shape degree 5 (gs5.py -> scratch/M309_ref/gs5.json), and re-compare degrees 2-4 (gs5 is an independent rerun of
the GS side of gs3 with the scaling i1 = 1 restored).
Usage (repo root): swarm/sw run M309 swarm/M309/cmp8.py
"""
import json
import sympy as sp

loc = {nm: sp.Symbol(nm) for nm in "b20 j2 j4 j6 pp6 pp8 F5_0".split()}
gs = {k_: sp.sympify(v_, locals=loc) for k_, v_ in json.load(open("scratch/M309_ref/gs5.json")).items()}
P8 = json.load(open("scratch/M309_ref/fibre_P8.json"))
st = {k_: sp.sympify(v_, locals=loc) for k_, v_ in P8["P8"][0].items()}
st7 = {k_: sp.sympify(v_, locals=loc) for k_, v_ in P8["P7"].items()}
b20 = loc["b20"]
P6 = {"b02": 3*b20 - 2, "b11": 0, "F2_0": 0, "c30": b20**2 - sp.Rational(17, 24)*b20 + sp.Rational(59, 96),
      "c12": -3*b20**2 + sp.Rational(47, 8)*b20 - sp.Rational(61, 32), "c21": 0, "c03": 0, "F3_0": 0}
ok = True


def check(name, strict, g):
    global ok
    z = sp.simplify(sp.expand(strict - g)) == 0
    ok &= z
    print(f"   {name}: strict = GS: {z}" + ("" if z else f"   strict {sp.factor(strict)}  GS {sp.factor(g)}"))


print("degrees 2, 3 (P5, P6 strict, gauge f3 = 0):")
for nm, val in P6.items():
    check(nm, val, gs[nm])
print("degree 4 (P7 strict, gauge f3 = 0):")
for nm in ("e40", "e31", "e22", "e13", "e04", "F4_0"):
    check(nm, st7[nm], gs[nm])
print("degree 5 (P8 strict, gauge f5 = 0):")
f5 = loc["F5_0"]
for nm in ("g50", "g41", "g32", "g23", "g14", "g05"):
    check(nm, st[nm].subs(f5, 0), gs[nm])
check("F5_0", sp.Integer(0), gs["F5_0"])
print("GS b_5 reads:", sorted({str(x) for nm in ("g50", "g32", "g14") for x in gs[nm].free_symbols}))
print("PASS cmp8" if ok else "FAIL cmp8")
