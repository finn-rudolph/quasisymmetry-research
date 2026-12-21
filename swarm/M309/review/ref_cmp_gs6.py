"""M309 referee: strict P9 (ref_solve.py 8 -> myfibre_8.json, gauge f3 = f5 = 0) against Grad-Shafranov at shape
degree 6 (ref_gs6.py -> gs_mine6.json).  Dictionary as ref_cmp_gs.py, plus pp8 = P4.
At degree 6 the GS scaling is NOT a symmetry of |B|: b = sqrt(F^2 + iota^2 |grad psi|^2)/R and both F^2 - 1 and
iota^2 |grad psi|^2 scale by l^2, while psi(a, c) and the disk map through degree 6 are invariant.  So GS at general
i1 is rebuilt from the i1 = 1 run: b_6(i1, ...) = b_6^(1)(i2/i1, i3/i1, P_j/i1^2) + [c(i1) - c(1)] q^3 with
c(i1) = (F2/3 + i1^2/4)/2 = -i1^2/24 - P2/6 (F2 = -i1^2 - P2, GS degree 4), and compared with strict at general j2.
Usage (repo root): SW_CORES=6-7 swarm/sw run M309 swarm/M309/review/ref_cmp_gs6.py
"""
import json
import sympy as sp

gs = json.load(open("scratch/M309_ref/gs_mine6.json"))
i2, i3, P2, P3, P4 = sp.symbols("i2 i3 P2 P3 P4")
loc = {"i2": i2, "i3": i3, "P2": P2, "P3": P3, "P4": P4}
G = {k_: sp.expand(sp.sympify(v_.replace("^", "**"), locals=loc)) for k_, v_ in gs.items()}
b20, j2, j4, j6, pp6, pp8, f3, f5, lam = sp.symbols("b2_0 j2 j4 j6 pp6 pp8 f3 f5 lam")
i1 = sp.Symbol("i1")
resc = {i2: i2/i1, i3: i3/i1, P2: P2/i1**2, P3: P3/i1**2, P4: P4/i1**2}
Gg = {k_: sp.expand(v_.subs(resc, simultaneous=True)) for k_, v_ in G.items()}
cc = lambda i1_, P2_: -i1_**2/24 - P2_/6
mult = {0: 1, 2: 3, 4: 3, 6: 1}
for k_, mlt in mult.items():
    Gg[f"b6_{k_}"] = sp.expand(Gg[f"b6_{k_}"] + mlt*(cc(i1, P2) - cc(1, P2/i1**2)))
G = Gg
dic = {j2: i1/2, j4: i2/4, j6: i3/8, pp6: P3, pp8: P4, b20: G["b2_0"], f3: 0, f5: 0}
mine = json.load(open("scratch/M309_ref/myfibre_8.json"))
ml = {"b2_0": b20, "j2": j2, "j4": j4, "j6": j6, "pp6": pp6, "pp8": pp8, "f3": f3, "f5": f5}
M = {k_: sp.sympify(v_, locals=ml) for blk in mine.values() for k_, v_ in blk.items()}
ok = True
for nm in [f"b{d}_{i}" for d in (3, 4, 5, 6) for i in range(d + 1)] + ["f4", "f6"]:
    st = M[nm]
    hom = sp.simplify(st.subs({j2: lam*j2, j4: lam*j4, j6: lam*j6, pp6: lam**2*pp6, pp8: lam**2*pp8},
                              simultaneous=True) - st) == 0
    eq = sp.simplify(sp.together(st.subs(dic)) - G[nm]) == 0
    ok &= eq
    print(f"   {nm}: strict = GS: {eq}; scaling-homogeneous: {hom}; reads {sorted(str(x) for x in st.free_symbols)}")
print("PASS: strict P9 (gauge f3 = f5 = 0) = GS through b_6, exact in all profiles (i1 general)" if ok else "FAIL")
