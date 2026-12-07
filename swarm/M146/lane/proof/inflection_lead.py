"""First open case (result.md, section 6): the 'inflection' stratum, in the form
       nu(t) = -1,  nu(d) = -1,  nu(c) = +1,   a, u, v, eta regular      (Kbar has a simple zero),
i.e. pole-order weights (t,c,d,a,u,v,e) = (1,-1,1,0,0,0,0).  With x = t*c (a unit on the stratum) this script
computes, with all constants symbolic, the leading forms of D(u), D(v), D(eta) and of the eight rows, checks which
constants occur, and writes them as polynomials in (t,x,d,a,u,v,e,dl,omF,omG) to inflection_lead.txt for
inflection_lead.sing.      Run from proof/:   python3 inflection_lead.py ; Singular -q < inflection_lead.sing
"""
import sys
sys.path.insert(0, "../rows")
import laurent
from laurent import ALL, CHART, CONST
L = laurent.load("../rows")
ix = {n: i for i, n in enumerate(ALL)}
TH = dict(t=1, c=-1, d=1, a=0, u=0, v=0, e=0)
def order(ex): return sum(ex[ix[k]] * w for k, w in TH.items())
def lead(f):
    m = max(order(ex) for ex in f)
    return m, {ex: co for ex, co in f.items() if order(ex) == m}
def export(tp):
    """c = x/t; multiply by a power of t and of x to clear denominators; return Singular string."""
    rows = []
    for ex, co in tp.items():
        i, j = ex[ix["t"]], ex[ix["c"]]
        rows.append((i - j, j, ex, co))
    mt, mx = min(r[0] for r in rows), min(r[1] for r in rows)
    md = min(r[2][ix["d"]] for r in rows)
    terms = []
    for it, jx, ex, co in rows:
        mon = [f"t^{it - mt}", f"x^{jx - mx}", f"d^{ex[ix['d']] - md}"]
        for n in ("a", "u", "v", "e", "dl", "omF", "omG"):
            if ex[ix[n]]: mon.append(f"{n}^{ex[ix[n]]}")
        terms.append(f"({co})*" + "*".join(mon))
    return "+".join(terms)
out = []
for name in ("u", "v", "e") + laurent.ROWS:
    f = L.field[name] if name in CHART else L.chart[name]
    m, tp = lead(f)
    cs = sorted({k for ex in tp for k in CONST if ex[ix[k]]})
    assert set(cs) <= {"dl", "omF", "omG"}, (name, cs)
    print(f"{name}: leading pole order {m}, {len(tp)} terms, constants {cs}")
    out.append(f"poly L_{name.split('_')[0]} = {export(tp)};")
open("inflection_lead.txt", "w").write("\n".join(out) + "\n")
print("wrote inflection_lead.txt")
