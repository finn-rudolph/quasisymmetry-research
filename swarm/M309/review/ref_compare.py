"""M309 referee: compare the lane's X87-engine rows (rows.py -> rows_circle_6.json, rows8.py -> rows_circle_7.json)
with the referee's own exporter (ref_rows.py -> myrows_7.json) as polynomials in all remaining data, on the circle
with constant data: k = 1, sigma = 0, all l-derivatives 0, I2 = 0 (degree-1 pairing), pp = 0 (lane sets it 0).
Usage (repo root): SW_CORES=6-7 swarm/sw run M309 swarm/M309/review/ref_compare.py
"""
import json
import sympy as sp

mine = json.load(open("scratch/M309_ref/myrows_7.json"))
mn = mine.pop("names")
msy = {nm: sp.Symbol(nm) for nm in mn}
P = lambda s, loc: sp.expand(sp.sympify(s.replace("^", "**"), locals=loc))
ren = {}
for d, s in {2: "b20 b11 b02", 3: "c30 c21 c12 c03", 4: "e40 e31 e22 e13 e04", 5: "g50 g41 g32 g23 g14 g05",
             6: "h60 h51 h42 h33 h24 h15 h06", 7: "k70 k61 k52 k43 k34 k25 k16 k07"}.items():
    for i, nm in enumerate(s.split()):
        ren[nm] = f"b{d}_{i}"
for d, s in {1: "B10 B01", 2: "a20 a11 a02", 3: "a30 a21 a12 a03", 4: "d40 d31 d22 d13 d04",
             5: "y50 y41 y32 y23 y14 y05", 6: "z60 z51 z42 z33 z24 z15 z06"}.items():
    for i, nm in enumerate(s.split()):
        ren[nm] = f"be{d}_{i}"
for m in range(2, 8):
    ren[f"F{m}_0"] = f"f{m}"
ok_all = True
for fname in ("scratch/M309_ref/rows_circle_6.json", "scratch/M309_ref/rows_circle_7.json"):
    try:
        lane = json.load(open(fname))
    except FileNotFoundError:
        print(fname, "missing")
        continue
    ln = lane.pop("names")
    lsy = {nm: sp.Symbol(nm) for nm in ln}
    sub = {}
    for nm in ln:
        if nm in ("k", "L"):
            sub[lsy[nm]] = 1
        elif nm == "s" or (nm.startswith("F") and not nm.endswith("_0")) or nm in ("I2", "pp", "F", "Fp"):
            sub[lsy[nm]] = 0
        elif nm in ren:
            sub[lsy[nm]] = msy[ren[nm]]
        elif nm in msy:
            sub[lsy[nm]] = msy[nm]
        else:
            sub[lsy[nm]] = sp.Symbol("UNMAPPED_" + nm)
    msub = {msy["I2"]: 0, msy["pp"]: 0}
    for key in sorted(lane):
        a = sp.expand(P(lane[key], lsy).subs(sub))
        b = sp.expand(P(mine[key], msy).subs(msub))
        diff = sp.expand(a - b)
        ok = diff == 0
        ok_all &= ok
        print(f"{fname.split('/')[-1]} {key}: lane {len(sp.Add.make_args(a))} terms, referee "
              f"{len(sp.Add.make_args(b))} terms: {'EQUAL' if ok else 'DIFFER'}", flush=True)
        if not ok:
            print("   difference:", str(diff)[:400])
print("PASS rows identical" if ok_all else "FAIL")
