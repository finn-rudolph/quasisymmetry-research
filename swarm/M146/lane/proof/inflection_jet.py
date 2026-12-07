"""Inflection stratum: leading forms of the rows in JET form (jets r2..r6, s2..s6 regular, weight 0).
Coordinates: t = 1/zeta, c = x*zeta, d = y/zeta.  Writes inflection_jet.txt (top layer of each jet row at t=1,
times a monomial in x,y).   Run from proof/:  python3 inflection_jet.py ; Singular -q < inflection_jet.sing
"""
import sys
sys.path.insert(0, "../rows")
import laurent
from laurent import ALL, CHART, CONST, JETS
L = laurent.load("../rows")
NAMES = ALL + JETS
ix = {n: i for i, n in enumerate(NAMES)}
def order(ex): return ex[ix["t"]] - ex[ix["c"]] + ex[ix["d"]]
out = []
for name in laurent.ROWS:
    f = L.jet[name]
    m = max(order(ex) for ex in f)
    mc = max(order(ex) for ex in L.chart[name])
    lay = {ex: co for ex, co in f.items() if order(ex) == m}
    px = min(ex[ix["c"]] for ex in lay); py = min(ex[ix["d"]] for ex in lay)
    cs = sorted({k for ex in lay for k in CONST if ex[ix[k]]})
    js = sorted({k for ex in lay for k in JETS if ex[ix[k]]})
    nm = name.split("_")[0]
    print(f"{nm}: jet-form top order {m} (chart form: {mc}); {len(lay)} terms; constants {cs}; jets {js}")
    terms = []
    for ex, co in lay.items():
        mon = [f"x^{ex[ix['c']] - px}", f"y^{ex[ix['d']] - py}"]
        for n in ("a", "u", "v") + CONST + JETS:
            if ex[ix[n]]: mon.append(f"{n}^{ex[ix[n]]}")
        terms.append(f"({co})*" + "*".join(mon))
    out.append(f"poly LJ_{nm} = {'+'.join(terms)};")
open("inflection_jet.txt", "w").write("\n".join(out) + "\n")
print("wrote inflection_jet.txt")
