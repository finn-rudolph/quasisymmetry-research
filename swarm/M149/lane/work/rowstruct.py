import sys
sys.path.insert(0, "rows")
import qform
from fractions import Fraction
Q = qform.load("rows")
V = qform.VARS; IDX = qform.IDX
def show(f, maxterms=60):
    out = []
    for ex, co in sorted(f.items(), key=lambda kv: kv[0], reverse=True)[:maxterms]:
        m = "*".join(f"{V[i]}^{e}" if e != 1 else V[i] for i, e in enumerate(ex) if e)
        out.append(f"{co}*{m}" if m else f"{co}")
    return " + ".join(out) + (" ..." if len(f) > maxterms else "")
L5 = ("hFFFF", "mFFF", "mFFG", "mFGG", "mGGG")
for name in qform.ROWS:
    f = Q[name]
    # which constants appear
    used = sorted({V[i] for ex in f for i, e in enumerate(ex) if e and V[i] in qform.CONST})
    maxj = max((int(V[i][1:]) if V[i][1] != 'b' else int(V[i][2:])) for ex in f for i, e in enumerate(ex) if e and V[i].startswith("q"))
    print(name, len(f), "consts:", used, "max jet", maxj)
    for cst in L5:
        i = IDX[cst]
        co = {}
        for ex, c in f.items():
            if ex[i]:
                assert ex[i] == 1
                k = list(ex); k[i] = 0
                co[tuple(k)] = c
        if co:
            print("   coeff of", cst, ":", show(co))
