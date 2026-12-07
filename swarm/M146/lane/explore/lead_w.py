import sys
sys.path.insert(0, "../rows")
import laurent
from laurent import ALL, CHART, CONST
L = laurent.load("../rows")
ix = {n: i for i, n in enumerate(ALL)}
w = [int(x) for x in sys.argv[1:8]]
TH = dict(zip(CHART, w))
def order(ex): return sum(ex[ix[k]] * wk for k, wk in TH.items())
for name in list(CHART) + list(laurent.ROWS):
    f = L.field[name] if name in CHART else L.chart[name]
    m = max(order(ex) for ex in f)
    tp = {ex: co for ex, co in f.items() if order(ex) == m}
    cs = sorted({k for ex in tp for k in CONST if ex[ix[k]]})
    print(name, "lead order", m, "terms", len(tp), "consts", cs)
    if len(tp) <= int(sys.argv[8]) if len(sys.argv) > 8 else 6:
        for ex, co in sorted(tp.items()):
            print("     ", co, "*", "*".join(f"{n}^{e}" for n, e in zip(ALL, ex) if e))
