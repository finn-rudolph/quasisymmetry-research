"""M152 referee: hypothesis of clause G for the canonical field at the weights (R2), constants at weight 0.
For each component D_xi (and A) and each term, the weight of its chart-symbol part must be <= wt(xi) + 1
(A: <= 2, the weight of eta).  ci, di, ti are 1/c, 1/d, 1/t.  Usage: python weights.py FIELD_TXT"""
import re, sys
import sympy as sp

W = dict(t=-2, ti=2, c=1, ci=-1, d=1, di=-1, a=1, u=1, v=1, e=2)
CW = dict(dl=3, hF=2, hFF=2, hFFF=2, hFFFF=2, omF=0, lFF=0, mFFF=0, omG=-1, lFG=-1, mFFG=-1,
          lGG=-2, mFGG=-2, mGGG=-3)
target = dict(D_t=-1, D_c=2, D_d=2, D_a=2, D_u=2, D_v=2, D_e=3, A=2)
txt = open(sys.argv[1]).read()
syms = {n: sp.Symbol(n) for n in list(W) + list(CW)}
ok = True
for name, rhs in re.findall(r"poly (\w+) = ([^;]+);", txt):
    P = sp.Poly(sp.sympify(rhs.replace("^", "**"), locals=syms), *syms.values())
    ys, cs, tot = set(), set(), set()
    for mon, _ in P.terms():
        e = dict(zip(syms, mon))
        yw = sum(W[k] * e[k] for k in W)
        cw = sum(CW[k] * e[k] for k in CW)
        ys.add(yw); cs.add(cw); tot.add(yw + cw)
    good = max(ys) <= target[name] and tot == {target[name]}
    ok &= good
    print(f"{name}: {len(P.terms())} terms; total weight {sorted(tot)} (expected {target[name]}); "
          f"chart-symbol weight max {max(ys)} (<= {target[name]} needed); constant weights {sorted(cs)} -> "
          f"{'OK' if good else 'FAILS'}")
print("G hypothesis (constants at weight 0, sigma = 1):", "holds" if ok else "FAILS")
