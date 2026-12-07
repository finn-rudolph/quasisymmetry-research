"""Inflection stratum: the top NL layers in zeta of D(x) for the seven coordinates and of the eight rows, in the
coordinates  t = 1/zeta, c = x*zeta, d = y/zeta   (monomial t^i c^j d^k -> zeta^(-(i-j+k)) x^j y^k).
Writes inflection_layers.txt: for each f a Singular polynomial  Z_f = sum_k z^k * (layer m-k), k = 0..NL-1,
multiplied by a monomial sh_f in x, y (written for the field components only) to clear denominators;
all constants symbolic.  Usage (from proof/):  python3 inflection_layers.py [NL]
"""
import sys
sys.path.insert(0, "../rows")
import laurent
from laurent import ALL, CHART, CONST
NL = int(sys.argv[1]) if len(sys.argv) > 1 else 3
L = laurent.load("../rows")
ix = {n: i for i, n in enumerate(ALL)}
def order(ex): return ex[ix["t"]] - ex[ix["c"]] + ex[ix["d"]]
out = []; allc = set()
for name in ("u", "v", "e") + laurent.ROWS:
    f = L.field[name] if name in CHART else L.chart[name]
    m = max(order(ex) for ex in f)
    keep = {ex: co for ex, co in f.items() if order(ex) > m - NL}
    px = min(ex[ix["c"]] for ex in keep); py = min(ex[ix["d"]] for ex in keep)
    nm = name.split("_")[0]
    terms = []
    for ex, co in keep.items():
        mon = [f"z^{m - order(ex)}", f"x^{ex[ix['c']] - px}", f"y^{ex[ix['d']] - py}"]
        for n in ("a", "u", "v", "e") + CONST:
            if ex[ix[n]]: mon.append(f"{n}^{ex[ix[n]]}")
        terms.append(f"({co})*" + "*".join(mon))
    for k in range(NL):
        cs = sorted({c for ex in keep if order(ex) == m - k for c in CONST if ex[ix[c]]}); allc |= set(cs)
        print(f"{nm}: layer {m - k}: {sum(1 for ex in keep if order(ex) == m - k)} terms, constants {cs}")
    out.append(f"poly Z_{nm} = {'+'.join(terms)};")
    out.append(f"int m_{nm} = {m};")
    if name in CHART: out.append(f"poly sh_{nm} = x^{-px}*y^{-py};")
open("inflection_layers.txt", "w").write("\n".join(out) + "\n")
print("constants occurring:", sorted(allc))
