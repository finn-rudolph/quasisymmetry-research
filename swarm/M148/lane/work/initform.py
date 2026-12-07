"""Initial forms of the field and the rows with respect to an integer weight vector.
usage: python3 initform.py '{"d":1,"v":-1,"e":-1}' [min|max]   (weights of unnamed chart variables are 0)
Prints, for each row, the extreme weight and the initial form (Singular syntax, with ti ci di).
"""
import sys, json
sys.path.insert(0, "../rows")
import laurent
from fractions import Fraction

def tostr(f, names=laurent.ALL):
    inv = {"t": "ti", "c": "ci", "d": "di"}
    out = []
    for ex, co in sorted(f.items(), reverse=True):
        mon = []
        for n, e in zip(names, ex):
            if e > 0:
                mon.append(n if e == 1 else f"{n}^{e}")
            elif e < 0:
                mon.append(inv[n] if e == -1 else f"{inv[n]}^{-e}")
        s = str(co) if co.denominator == 1 else f"{co.numerator}/{co.denominator}"
        out.append("*".join([s] + mon))
    return "+".join(out).replace("+-", "-") if out else "0"

def wt(ex, w):
    return sum(a * b for a, b in zip(ex, w))

def init(f, w, mode="min"):
    ws = {k: wt(k, w) for k in f}
    m = min(ws.values()) if mode == "min" else max(ws.values())
    return m, {k: v for k, v in f.items() if ws[k] == m}

if __name__ == "__main__":
    wd = json.loads(sys.argv[1])
    mode = sys.argv[2] if len(sys.argv) > 2 else "min"
    w = [wd.get(n, 0) for n in laurent.ALL]
    L = laurent.load("../rows")
    for n in laurent.CHART:
        m, g = init(L.field[n], w, mode)
        print(f"// D_{n}: weight {m}, {len(g)} terms")
        print(f"poly I_D{n} = {tostr(g)};")
    m, g = init(L.A, w, mode)
    print(f"// A: weight {m}, {len(g)} terms")
    print(f"poly I_A = {tostr(g)};")
    for n in laurent.ROWS:
        m, g = init(L.chart[n], w, mode)
        print(f"// {n}: weight {m}, {len(g)} terms")
        print(f"poly I_{n[:2]} = {tostr(g)};")
