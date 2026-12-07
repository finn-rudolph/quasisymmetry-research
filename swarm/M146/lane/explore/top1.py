import sys
sys.path.insert(0, "../rows")
import laurent
from laurent import ALL, CHART, CONST
from fractions import Fraction
L = laurent.load("../rows")
idx = {n:i for i,n in enumerate(ALL)}
def deg(ex, w):
    return sum(ex[idx[k]]*wk for k,wk in w.items())
def top(f, w):
    m = max(deg(ex,w) for ex in f)
    return m, {ex:co for ex,co in f.items() if deg(ex,w)==m}
def consts_in(f):
    s=set()
    for ex in f:
        for k in CONST:
            if ex[idx[k]]: s.add(k)
    return sorted(s)
def show(f, maxterms=60):
    out=[]
    for ex,co in sorted(f.items()):
        mon="*".join(f"{n}^{e}" if e!=1 else n for n,e in zip(ALL,ex) if e)
        out.append(f"{co}*{mon}")
    return " + ".join(out[:maxterms]) + (" ..." if len(out)>maxterms else "")
wA = dict(t=1,c=1,d=1,a=1,u=1,v=1,e=2)
# scaling weights check
wS = dict(t=-2,c=1,d=1,a=1,u=1,v=1,e=2,dl=3,hF=2,hFF=2,omG=-1,lFG=-1,lGG=-2)
for name in ["A"]:
    f = L.A
    print(name, "scaling weights:", sorted(set(deg(ex,wS) for ex in f)))
print("D_e scaling weights:", sorted(set(deg(ex,wS) for ex in L.field["e"])))
for name in laurent.ROWS:
    f = L.chart[name]
    ws = sorted(set(deg(ex,wS) for ex in f))
    m, tp = top(f, wA)
    print(name, "nterms", len(f), "scalingweights(with unknown consts 0):", ws[:6], "...", "topdeg(all-large):", m, "nterms top:", len(tp), "consts:", consts_in(tp))
    if len(tp) < 80: print("   ", show(tp))
