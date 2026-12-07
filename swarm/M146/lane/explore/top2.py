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
def sing(f, drop=()):
    out=[]
    for ex,co in sorted(f.items()):
        mon=[]
        for n,e in zip(ALL,ex):
            if not e or n in drop: continue
            if n in ("t","c","d") and e<0: mon.append(f"{n}i^{-e}")
            else: mon.append(f"{n}^{e}")
        out.append(f"({co})" + ("*" if mon else "") + "*".join(mon))
    return "+".join(out)
wA = dict(t=1,c=1,d=1,a=1,u=1,v=1,e=2)
lines=[]
for k in CHART:
    f = L.field[k]
    m, tp = top(f, wA)
    print("D_"+k, "topdeg", m, "nterms", len(tp), "consts", consts_in(tp))
    # t-exponent minus dl-exponent
    print("    i-j:", sorted(set(ex[idx['t']]-ex[idx['dl']] for ex in tp)))
    lines.append(f"poly T_{k} = {sing(tp, drop=('dl',))};")
for name in laurent.ROWS:
    f = L.chart[name]
    m, tp = top(f, wA)
    print(name, "topdeg", m, "i-j:", sorted(set(ex[idx['t']]-ex[idx['dl']] for ex in tp)),
          "t-exps:", sorted(set(ex[idx['t']] for ex in tp)), "c-exps:", sorted(set(ex[idx['c']] for ex in tp)), "d-exps:", sorted(set(ex[idx['d']] for ex in tp)),
          "e-exps:", sorted(set(ex[idx['e']] for ex in tp)))
    lines.append(f"poly T{name[1]} = {sing(tp, drop=('dl',))};")
open("top_alllarge.txt","w").write("\n".join(lines)+"\n")
