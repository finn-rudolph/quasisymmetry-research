"""Inflection stratum, next order (result.md, section 6.2).
Coordinates adapted to the stratum:  zeta = 1/t,  x = t*c,  y = d/t  (x, y units, zeta a uniformizer), i.e.
t = 1/zeta, c = x*zeta, d = y/zeta.  A Laurent monomial t^i c^j d^k becomes zeta^(-(i-j+k)) x^j y^k.
For D(u), D(v), D(eta) and the eight rows this script writes the two top layers in zeta
     f = zeta^(-m) ( L_f + zeta * M_f + ... ),      L_f, M_f Laurent polynomials in x, y, polynomial in a,u,v,e,
each multiplied by one common monomial x^p y^q (exported as  sh_f) to clear denominators, with all constants
symbolic, to inflection_sub.txt.   Run from proof/:  python3 inflection_sub.py ; Singular -q < inflection_sub.sing
"""
import sys
sys.path.insert(0, "../rows")
import laurent
from laurent import ALL, CHART, CONST
L = laurent.load("../rows")
ix = {n: i for i, n in enumerate(ALL)}
def order(ex): return ex[ix["t"]] - ex[ix["c"]] + ex[ix["d"]]
def layers(f):
    m = max(order(ex) for ex in f)
    return m, {ex: co for ex, co in f.items() if order(ex) == m}, {ex: co for ex, co in f.items() if order(ex) == m - 1}
def export(tp, px, py):
    terms = []
    for ex, co in tp.items():
        mon = [f"x^{ex[ix['c']] - px}", f"y^{ex[ix['d']] - py}"]
        for n in ("a", "u", "v", "e") + CONST:
            if ex[ix[n]]: mon.append(f"{n}^{ex[ix[n]]}")
        terms.append(f"({co})*" + "*".join(mon))
    return "+".join(terms) if terms else "0"
out = []
allc = set()
for name in ("u", "v", "e") + laurent.ROWS:
    f = L.field[name] if name in CHART else L.chart[name]
    m, l0, l1 = layers(f)
    both = list(l0) + list(l1)
    px = min(ex[ix["c"]] for ex in both); py = min(ex[ix["d"]] for ex in both)
    c0 = sorted({k for ex in l0 for k in CONST if ex[ix[k]]}); c1 = sorted({k for ex in l1 for k in CONST if ex[ix[k]]})
    allc |= set(c0) | set(c1)
    nm = name.split("_")[0]
    print(f"{nm}: top order {m}; layer m: {len(l0)} terms, constants {c0}; layer m-1: {len(l1)} terms, constants {c1}; shift x^{-px} y^{-py}")
    out.append(f"poly L_{nm} = {export(l0, px, py)};")
    out.append(f"poly M_{nm} = {export(l1, px, py)};")
    if name in CHART: out.append(f"poly sh_{nm} = x^{-px}*y^{-py};")
open("inflection_sub.txt", "w").write("\n".join(out) + "\n")
print("constants occurring:", sorted(allc))
print("wrote inflection_sub.txt")
