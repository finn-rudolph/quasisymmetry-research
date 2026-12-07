import sys
sys.path.insert(0, "rows")
import laurent
from fractions import Fraction
L = laurent.load("rows")
ALL = laurent.ALL
def show(f, maxterms=400):
    out = []
    for ex, co in sorted(f.items(), key=lambda kv: kv[0], reverse=True)[:maxterms]:
        m = "*".join(f"{ALL[i]}^{e}" if e != 1 else ALL[i] for i, e in enumerate(ex) if e)
        out.append(f"{co}*{m}" if m else f"{co}")
    return " + ".join(out) + (" ..." if len(f) > maxterms else "")
R0 = L.chart["R0_Xi"]
ie = ALL.index("e")
parts = {}
for ex, co in R0.items():
    k = list(ex); p = k[ie]; k[ie] = 0
    parts.setdefault(p, {})[tuple(k)] = co
for p in sorted(parts):
    print("eta^%d:" % p, len(parts[p]), "terms")
    if len(parts[p]) < 200:
        print("   ", show(parts[p]))
