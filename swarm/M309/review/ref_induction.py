"""M309 referee: scope check of "constant data" at m = 5, 6, 7 (M294 verdict 6 induction, one to three orders up).
On the circle at n = 0 (k = 1, sigma = 0, I2 = 0), with b QS, beta_d constant (radial equation) and f_2..f_(m-1)
constant, the m-rows read f_m only as c_m0 = (m/(m+1)) f_m' and no other jet of f_m or of any higher f.
So a periodic f_m has f_m' = const = 0 at each step: the data are constant along the axis at every order reached.
Input: the lane's X87 rows with l-dependent f_m (scratch/M309_ref/rows_circle_7.json, rerun of rows8.py).
Usage (repo root): SW_CORES=6-7 swarm/sw run M309 swarm/M309/review/ref_induction.py
"""
import json
import sympy as sp

d = json.load(open("scratch/M309_ref/rows_circle_7.json"))
names = d.pop("names")
sy = {nm: sp.Symbol(nm) for nm in names}
base = {sy["k"]: 1, sy["L"]: 1, sy["s"]: 0, sy["I2"]: 0}
ok = True
for m in range(2, 8):
    lower = {sy[nm]: 0 for nm in names if nm.startswith("F") and "_" in nm
             and int(nm[1:nm.index("_")]) < m and not nm.endswith("_0")}
    for j in range(m):
        e = sp.expand(sp.sympify(d[f"c{m}{j}"].replace("^", "**"), locals=sy).subs(base).subs(lower))
        fj = sorted(str(x) for x in e.free_symbols if str(x).startswith("F") and "_" in str(x)
                    and int(str(x)[1:str(x).index("_")]) >= m)
        if j == 0:
            co = sp.diff(e, sy[f"F{m}_1"])
            rest = sp.expand(e - co*sy[f"F{m}_1"])
            good = co == sp.Rational(m, m + 1) and not any(str(x).startswith(f"F{m}_") or
                                                           (str(x).startswith("F") and int(str(x)[1:str(x).index("_")]) > m)
                                                           for x in rest.free_symbols if "_" in str(x))
            print(f"m={m} c{m}0: coefficient of f{m}' = {co}; other f_(>=m) jets: "
                  f"{sorted(str(x) for x in rest.free_symbols if str(x).startswith('F') and '_' in str(x) and int(str(x)[1:str(x).index('_')]) >= m)}")
        else:
            good = fj == []
            if fj:
                print(f"m={m} c{m}{j}: reads {fj}")
        ok &= good
    print(f"m={m}: {'induction step holds' if ok else 'FAILS'}", flush=True)
print("PASS induction m = 2..7: constant data are forced" if ok else "FAIL")
